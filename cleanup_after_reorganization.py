"""
cleanup_after_reorganization.py
Python script to delete duplicate files from root after reorganization
"""
import os
import sys
from pathlib import Path

def main():
    print("=" * 60)
    print("Cleanup Script - Remove Duplicates")
    print("=" * 60)
    print()
    
    base_dir = Path(__file__).parent
    
    # Check if reorganization is complete
    print("[1/5] Checking reorganization...")
    required_dirs = ["claude-version", "gemini-voice-version", "shared", "documentation"]
    all_exist = True
    
    for dir_name in required_dirs:
        dir_path = base_dir / dir_name
        if not dir_path.exists():
            print(f"❌ ERROR: {dir_name}/ not found!")
            print(f"   Please run reorganization script first.")
            all_exist = False
    
    if not all_exist:
        print("\n⚠️  Reorganization not complete. Exiting...")
        input("Press Enter to exit...")
        sys.exit(1)
    
    print("✓ All required directories found")
    print()
    
    # Ask for confirmation
    print("⚠️  WARNING: This will DELETE files from the root directory!")
    print("   Original files have been copied to subdirectories.")
    print()
    response = input("Do you want to proceed with cleanup? (Y/N): ")
    
    if response.upper() != 'Y':
        print("\nCleanup cancelled.")
        sys.exit(0)
    
    print()
    
    # Define files to delete
    files_to_delete = {
        "Claude files": [
            "screen_monitor.py",
            "config.py",
            "requirements.txt"
        ],
        "Gemini files": [
            "screen_monitor_gemini.py",
            "config_gemini.py",
            "requirements_gemini.txt"
        ],
        "Shared files": [
            "utils.py"
        ],
        "Documentation files": [
            "COMPARISON.md",
            "GEMINI_VOICE_GUIDE.md",
            "FILE_INDEX.md",
            "SETUP_GUIDE.md",
            "QUICKSTART.md"
        ]
    }
    
    step = 2
    total_deleted = 0
    
    for category, files in files_to_delete.items():
        print(f"[{step}/5] Deleting {category}...")
        
        for filename in files:
            file_path = base_dir / filename
            if file_path.exists():
                try:
                    file_path.unlink()
                    print(f"  ✓ Deleted: {filename}")
                    total_deleted += 1
                except Exception as e:
                    print(f"  ❌ Error deleting {filename}: {e}")
            else:
                print(f"  ⚠ Skipped: {filename} (not found)")
        
        step += 1
        print()
    
    # Summary
    print("=" * 60)
    print("✅ CLEANUP COMPLETE!")
    print("=" * 60)
    print()
    print(f"📊 Statistics:")
    print(f"   • Files deleted: {total_deleted}")
    print()
    print("📁 Root directory is now clean!")
    print("📂 Files organized in subdirectories:")
    print("   • claude-version/")
    print("   • gemini-voice-version/")
    print("   • shared/")
    print("   • documentation/")
    print()
    print("ℹ️  Kept in root:")
    print("   • README.md (master overview)")
    print("   • START_HERE.md (quick start)")
    print("   • REORGANIZATION_GUIDE.md")
    print("   • QUICK_REORGANIZE.md")
    print("   • Reorganization scripts")
    print("   • Launcher scripts (optional - can delete manually)")
    print()
    print("🎯 Next Steps:")
    print("   1. Navigate to: claude-version/ or gemini-voice-version/")
    print("   2. Read README.md in that folder")
    print("   3. Run the launcher script")
    print()
    
    input("Press Enter to exit...")

if __name__ == "__main__":
    main()
