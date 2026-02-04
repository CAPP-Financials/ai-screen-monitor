"""
Script to reorganize project into separate directories for Claude and Gemini
"""
import os
import shutil
from pathlib import Path

# Get current directory
base_dir = Path(__file__).parent

# Create subdirectories
claude_dir = base_dir / "claude-version"
gemini_dir = base_dir / "gemini-voice-version"
shared_dir = base_dir / "shared"
docs_dir = base_dir / "documentation"

# Create directories
for dir_path in [claude_dir, gemini_dir, shared_dir, docs_dir]:
    dir_path.mkdir(exist_ok=True)
    print(f"✅ Created: {dir_path.name}/")

# Define file mappings
claude_files = [
    "screen_monitor.py",
    "config.py",
    "requirements.txt",
    "run_screen_monitor.ps1"
]

gemini_files = [
    "screen_monitor_gemini.py",
    "config_gemini.py",
    "requirements_gemini.txt",
    "run_gemini_voice.ps1"
]

shared_files = [
    "utils.py"
]

doc_files = [
    "README.md",
    "START_HERE.md",
    "COMPARISON.md",
    "GEMINI_VOICE_GUIDE.md",
    "FILE_INDEX.md",
    "SETUP_GUIDE.md",
    "QUICKSTART.md"
]

# Move files
def move_files(file_list, target_dir, category):
    for filename in file_list:
        src = base_dir / filename
        if src.exists():
            dst = target_dir / filename
            shutil.copy2(src, dst)
            print(f"  📄 Copied {filename} → {target_dir.name}/")
        else:
            print(f"  ⚠️  {filename} not found, skipping")

print("\n📦 Moving Claude files...")
move_files(claude_files, claude_dir, "Claude")

print("\n📦 Moving Gemini files...")
move_files(gemini_files, gemini_dir, "Gemini")

print("\n📦 Moving shared files...")
move_files(shared_files, shared_dir, "Shared")

print("\n📦 Moving documentation files...")
move_files(doc_files, docs_dir, "Documentation")

# Create README files in each directory
claude_readme = """# Claude Sonnet 4.5 Screen Monitor

## Quick Start

```powershell
# Set API key
$env:ANTHROPIC_API_KEY="sk-ant-your-key-here"

# Run
.\\run_screen_monitor.ps1
```

## Files
- `screen_monitor.py` - Main application
- `config.py` - Configuration settings
- `requirements.txt` - Dependencies
- `run_screen_monitor.ps1` - Launcher

## Cost
- 1 FPS: $124/month
- 3 FPS: $371/month
- 5 FPS: $618/month

**For detailed docs, see ../documentation/**
"""

gemini_readme = """# Gemini 2.0 Flash Voice-Activated Screen Monitor

## Quick Start

```powershell
# Set API key (FREE tier available!)
$env:GOOGLE_API_KEY="your-google-key-here"

# Run
.\\run_gemini_voice.ps1

# Say: "Let's go live with screen" 🎤
```

## Files
- `screen_monitor_gemini.py` - Main application with voice
- `config_gemini.py` - Configuration with voice settings
- `requirements_gemini.txt` - Dependencies (includes voice libs)
- `run_gemini_voice.ps1` - Launcher

## Cost (97% cheaper than Claude!)
- 1 FPS: $2.86/month
- 3 FPS: $8.55/month
- 5 FPS: $14.25/month

## Voice Commands
- **Activate**: "Let's go live with screen"
- **Pause**: "Stop screen monitoring"
- **Exit**: Ctrl+C

**For detailed docs, see ../documentation/**
"""

shared_readme = """# Shared Utilities

## Files
- `utils.py` - Cost estimation and helper functions

## Usage
Both Claude and Gemini versions use these shared utilities.

You can run the cost calculator directly:
```powershell
python utils.py
```
"""

docs_readme = """# Documentation

## Start Here
1. **START_HERE.md** - Complete overview (read this first!)
2. **README.md** - Master guide for both versions
3. **COMPARISON.md** - Detailed Claude vs Gemini comparison

## Setup Guides
- **GEMINI_VOICE_GUIDE.md** - Gemini setup with voice activation
- **QUICKSTART.md** - Claude quick start
- **SETUP_GUIDE.md** - General installation guide

## Reference
- **FILE_INDEX.md** - Complete file listing and structure

## Quick Links
- Claude version: `../claude-version/`
- Gemini version: `../gemini-voice-version/`
- Shared utilities: `../shared/`
"""

# Write README files
(claude_dir / "README.md").write_text(claude_readme)
print("\n✅ Created claude-version/README.md")

(gemini_dir / "README.md").write_text(gemini_readme)
print("✅ Created gemini-voice-version/README.md")

(shared_dir / "README.md").write_text(shared_readme)
print("✅ Created shared/README.md")

(docs_dir / "README.md").write_text(docs_readme)
print("✅ Created documentation/README.md")

print("\n" + "="*60)
print("✅ REORGANIZATION COMPLETE!")
print("="*60)
print("\n📁 New Structure:")
print("  claude-screen_monitor/")
print("  ├── claude-version/          (Claude Sonnet 4.5)")
print("  ├── gemini-voice-version/    (Gemini 2.0 + Voice)")
print("  ├── shared/                  (Common utilities)")
print("  └── documentation/           (All guides)")
print("\n🎯 Next Steps:")
print("  1. Navigate to claude-version/ or gemini-voice-version/")
print("  2. Read the README.md in that folder")
print("  3. Run the launcher script")
print()
