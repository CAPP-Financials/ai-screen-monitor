"""
setup_github.py
Python script to prepare and publish project to GitHub
"""
import os
import sys
import subprocess
from pathlib import Path
import re

def run_command(cmd):
    """Run a shell command and return output"""
    try:
        result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
        return result.returncode, result.stdout, result.stderr
    except Exception as e:
        return 1, "", str(e)

def main():
    print("=" * 70)
    print("GitHub Publication Setup Script")
    print("=" * 70)
    print()
    
    base_dir = Path(__file__).parent
    os.chdir(base_dir)
    
    # Step 1: Check prerequisites
    print("[1/7] Checking prerequisites...")
    
    # Check if git is installed
    returncode, stdout, stderr = run_command("git --version")
    if returncode == 0:
        print(f"  ✓ Git installed: {stdout.strip()}")
    else:
        print("  ✗ ERROR: Git is not installed!")
        print("    Download from: https://git-scm.com/downloads")
        input("\nPress Enter to exit...")
        sys.exit(1)
    
    # Step 2: Verify project organization
    print("\n[2/7] Verifying project organization...")
    required_dirs = ["claude-version", "gemini-voice-version", "shared", "documentation"]
    all_exist = True
    
    for dir_name in required_dirs:
        if (base_dir / dir_name).exists():
            print(f"  ✓ Found: {dir_name}/")
        else:
            print(f"  ✗ Missing: {dir_name}/")
            all_exist = False
    
    if not all_exist:
        print("\n  ⚠️  Please run reorganization first:")
        print("     python reorganize.py")
        input("\nPress Enter to exit...")
        sys.exit(1)
    
    # Step 3: Security check - Look for API keys
    print("\n[3/7] Scanning for API keys...")
    
    api_key_found = False
    patterns = [
        r"sk-ant-[a-zA-Z0-9]{20,}",
        r"AIza[a-zA-Z0-9_-]{35}",
        r'GOOGLE_API_KEY\s*=\s*["\'][^"\']+["\']',
        r'ANTHROPIC_API_KEY\s*=\s*["\'][^"\']+["\']'
    ]
    
    files_to_check = []
    for ext in ['*.py', '*.ps1', '*.bat']:
        files_to_check.extend(base_dir.glob(f"**/{ext}"))
    
    for filepath in files_to_check:
        if 'venv' in str(filepath) or '__pycache__' in str(filepath):
            continue
        
        try:
            content = filepath.read_text(encoding='utf-8', errors='ignore')
            for pattern in patterns:
                matches = re.findall(pattern, content)
                if matches:
                    print(f"  ⚠️  WARNING: Possible API key found!")
                    print(f"     File: {filepath.name}")
                    print(f"     Pattern: {pattern[:30]}...")
                    api_key_found = True
        except Exception:
            pass
    
    if api_key_found:
        print("\n  ❌ CRITICAL: Remove all API keys before publishing!")
        print("     API keys should ONLY be in environment variables")
        response = input("\n  Continue anyway? (NOT RECOMMENDED) (y/N): ")
        if response.lower() != 'y':
            print("\n  Publication cancelled for security.")
            input("\nPress Enter to exit...")
            sys.exit(1)
    else:
        print("  ✓ No API keys found in code")
    
    # Step 4: Check for sensitive files
    print("\n[4/7] Checking for sensitive files...")
    
    sensitive_files = [
        "conversation_history.json",
        "gemini_conversation_history.json",
        ".env",
        "api_keys.txt"
    ]
    
    found_sensitive = False
    for filename in sensitive_files:
        if (base_dir / filename).exists():
            print(f"  ⚠️  Found: {filename} (contains personal data)")
            found_sensitive = True
    
    if found_sensitive:
        print("  ℹ️  These files are in .gitignore (will not be uploaded)")
    else:
        print("  ✓ No sensitive files in root")
    
    # Step 5: Verify .gitignore exists
    print("\n[5/7] Checking .gitignore...")
    
    gitignore_path = base_dir / ".gitignore"
    if gitignore_path.exists():
        print("  ✓ .gitignore exists")
    else:
        print("  ⚠️  .gitignore not found - creating default...")
        
        gitignore_content = """# Python
__pycache__/
*.py[cod]
venv/
*.egg-info/

# API Keys
.env
*.key
*_key.txt

# Conversation History
*conversation_history.json

# Logs
*.log

# OS
.DS_Store
Thumbs.db
"""
        
        gitignore_path.write_text(gitignore_content)
        print("  ✓ Created .gitignore")
    
    # Step 6: Initialize Git repository
    print("\n[6/7] Initializing Git repository...")
    
    if (base_dir / ".git").exists():
        print("  ✓ Git repository already initialized")
    else:
        returncode, stdout, stderr = run_command("git init")
        if returncode == 0:
            print("  ✓ Git repository initialized")
        else:
            print(f"  ✗ Failed to initialize repository: {stderr}")
            input("\nPress Enter to exit...")
            sys.exit(1)
    
    # Step 7: Stage files
    print("\n[7/7] Staging files for commit...")
    
    run_command("git add .")
    returncode, stdout, stderr = run_command("git status --short")
    
    if stdout:
        print("  Files to be committed:")
        for line in stdout.strip().split('\n')[:20]:  # Show first 20 files
            print(f"    {line}")
        if len(stdout.strip().split('\n')) > 20:
            print(f"    ... and {len(stdout.strip().split('\n')) - 20} more files")
    
    # Summary
    print("\n" + "=" * 70)
    print("✅ GitHub Setup Complete!")
    print("=" * 70)
    print()
    
    print("🎯 Next Steps:")
    print()
    print("1. Create initial commit:")
    print('   git commit -m "Initial commit: AI Screen Monitor with Claude and Gemini"')
    print()
    print("2. Create GitHub repository:")
    print("   Visit: https://github.com/new")
    print("   Name: ai-screen-monitor")
    print("   Description: Real-time AI screen monitoring with voice activation")
    print("   Public/Private: Your choice")
    print("   DO NOT initialize with README (we have one)")
    print()
    print("3. Connect to GitHub:")
    print("   git remote add origin https://github.com/YOUR-USERNAME/ai-screen-monitor.git")
    print("   git branch -M main")
    print("   git push -u origin main")
    print()
    print("4. Configure repository on GitHub:")
    print("   - Add topics/tags (see GITHUB_PUBLICATION_GUIDE.md)")
    print("   - Enable Discussions and Issues")
    print("   - Add repository description")
    print()
    print("📚 For detailed instructions, see: GITHUB_PUBLICATION_GUIDE.md")
    print()
    print("🔒 Security Reminder:")
    print("   - Never commit API keys!")
    print("   - Check files before pushing!")
    print("   - Review .gitignore coverage")
    print()
    
    input("Press Enter to exit...")

if __name__ == "__main__":
    main()
