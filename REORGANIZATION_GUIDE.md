# 📂 PROJECT REORGANIZATION GUIDE

## 🎯 What This Does

Reorganizes your AI Screen Monitor project into a clean, organized structure with separate directories for:
- **Claude version** (Claude Sonnet 4.5)
- **Gemini version** (Gemini 2.0 Flash + Voice)
- **Shared utilities** (used by both)
- **Documentation** (all guides)

---

## 🚀 How to Reorganize (3 Easy Ways)

### Option 1: PowerShell Script (Recommended)

```powershell
# Run from project folder
.\reorganize_project.ps1
```

**Features:**
- ✅ Colorful output
- ✅ Creates all directories
- ✅ Copies all files
- ✅ Creates README files
- ✅ Preserves originals

### Option 2: Batch File (Simple)

```cmd
# Run from project folder
reorganize_project.bat
```

**Features:**
- ✅ Simple and fast
- ✅ Works on any Windows
- ✅ No PowerShell needed

### Option 3: Python Script

```powershell
# Run from project folder
python reorganize.py
```

**Features:**
- ✅ Cross-platform
- ✅ Detailed output
- ✅ Error handling

---

## 📁 New Directory Structure

### Before Reorganization:
```
claude-screen_monitor/
├── screen_monitor.py
├── screen_monitor_gemini.py
├── config.py
├── config_gemini.py
├── run_screen_monitor.ps1
├── run_gemini_voice.ps1
├── requirements.txt
├── requirements_gemini.txt
├── utils.py
├── README.md
├── START_HERE.md
├── COMPARISON.md
├── GEMINI_VOICE_GUIDE.md
├── FILE_INDEX.md
└── ... (all files mixed together)
```

### After Reorganization:
```
claude-screen_monitor/
│
├── claude-version/              ← Claude Sonnet 4.5
│   ├── screen_monitor.py
│   ├── config.py
│   ├── requirements.txt
│   ├── run_screen_monitor.ps1
│   └── README.md
│
├── gemini-voice-version/        ← Gemini 2.0 + Voice
│   ├── screen_monitor_gemini.py
│   ├── config_gemini.py
│   ├── requirements_gemini.txt
│   ├── run_gemini_voice.ps1
│   └── README.md
│
├── shared/                      ← Common utilities
│   ├── utils.py
│   └── README.md
│
├── documentation/               ← All guides
│   ├── START_HERE.md
│   ├── README.md
│   ├── COMPARISON.md
│   ├── GEMINI_VOICE_GUIDE.md
│   ├── FILE_INDEX.md
│   ├── SETUP_GUIDE.md
│   └── QUICKSTART.md
│
├── PROJECT_README.md            ← New master overview
├── reorganize_project.ps1       ← This reorganization script
├── reorganize_project.bat       ← Batch alternative
└── reorganize.py               ← Python alternative
```

---

## ✨ Benefits of This Structure

### 1. **No File Conflicts**
- Claude and Gemini files are completely separated
- No more confusion about which file belongs to which version
- Can't accidentally run wrong version

### 2. **Easy Navigation**
- Want Claude? Go to `claude-version/`
- Want Gemini? Go to `gemini-voice-version/`
- Need docs? Go to `documentation/`

### 3. **Clean Organization**
- Each version is self-contained
- Shared code in one place
- Documentation centralized

### 4. **Better Maintenance**
- Update one version without affecting the other
- Easy to add new features
- Simple to share specific versions

---

## 📝 What Gets Moved Where

### → claude-version/
```
✓ screen_monitor.py
✓ config.py
✓ requirements.txt
✓ run_screen_monitor.ps1
+ README.md (new, auto-created)
```

### → gemini-voice-version/
```
✓ screen_monitor_gemini.py
✓ config_gemini.py
✓ requirements_gemini.txt
✓ run_gemini_voice.ps1
+ README.md (new, auto-created)
```

### → shared/
```
✓ utils.py
+ README.md (new, auto-created)
```

### → documentation/
```
✓ README.md (master)
✓ START_HERE.md
✓ COMPARISON.md
✓ GEMINI_VOICE_GUIDE.md
✓ FILE_INDEX.md
✓ SETUP_GUIDE.md
✓ QUICKSTART.md (if exists)
+ README.md (new index, auto-created)
```

---

## 🎯 Using the New Structure

### To Use Claude Version:

```powershell
# Navigate to Claude directory
cd claude-version

# Read the README
cat README.md

# Set API key
$env:ANTHROPIC_API_KEY="sk-ant-your-key"

# Run!
.\run_screen_monitor.ps1
```

### To Use Gemini Voice Version:

```powershell
# Navigate to Gemini directory
cd gemini-voice-version

# Read the README
cat README.md

# Set API key
$env:GOOGLE_API_KEY="your-key"

# Run!
.\run_gemini_voice.ps1

# Say: "Let's go live with screen"
```

### To Access Documentation:

```powershell
# Navigate to documentation
cd documentation

# Read guides
cat START_HERE.md
cat COMPARISON.md
cat GEMINI_VOICE_GUIDE.md
```

---

## ⚠️ Important Notes

### 1. Original Files Preserved
The reorganization script **COPIES** files, not moves them.
- Original files remain in root directory
- You can safely delete them after verifying new structure
- Or keep them as backup

### 2. Shared Utilities
Both versions use `../shared/utils.py`:
- Cost calculator
- Helper functions
- Both versions reference this file

### 3. Virtual Environments
Each version creates its own `venv/`:
- `claude-version/venv/`
- `gemini-voice-version/venv/`
- They don't conflict with each other

---

## 🔧 After Reorganization

### Step 1: Verify Structure
```powershell
# Check directories exist
ls claude-version
ls gemini-voice-version
ls shared
ls documentation
```

### Step 2: Test Claude Version
```powershell
cd claude-version
.\run_screen_monitor.ps1
```

### Step 3: Test Gemini Version
```powershell
cd gemini-voice-version
.\run_gemini_voice.ps1
```

### Step 4: Clean Up (Optional)
```powershell
# Back to root
cd ..

# Delete original files if everything works
Remove-Item screen_monitor.py
Remove-Item screen_monitor_gemini.py
# ... (delete other originals)

# Or move them to a backup folder
mkdir original-files
Move-Item *.py original-files/
Move-Item *.md original-files/
```

---

## 📚 Documentation Updates

Each subdirectory gets a new README.md with:
- **Quick start** instructions
- **File list** for that directory
- **Cost information**
- **Links** to main documentation

The main documentation folder gets an index README.md with:
- Links to all guides
- Navigation help
- Quick reference

---

## 🎓 For Your GenAI Degree

This organization demonstrates:
- **Project structure** best practices
- **Separation of concerns** (different implementations)
- **DRY principle** (shared utilities)
- **Documentation** organization
- **Version management** without git branches

Perfect for showcasing **software engineering** skills alongside AI knowledge!

---

## 🚀 Quick Reference Card

```
┌─────────────────────────────────────────────────────┐
│  REORGANIZED PROJECT - QUICK REFERENCE              │
├─────────────────────────────────────────────────────┤
│  Reorganize:                                        │
│    .\reorganize_project.ps1  (PowerShell)          │
│    .\reorganize_project.bat  (Batch)               │
│    python reorganize.py      (Python)              │
├─────────────────────────────────────────────────────┤
│  Use Claude:                                        │
│    cd claude-version                                │
│    .\run_screen_monitor.ps1                        │
├─────────────────────────────────────────────────────┤
│  Use Gemini:                                        │
│    cd gemini-voice-version                          │
│    .\run_gemini_voice.ps1                          │
│    Say: "Let's go live with screen"                │
├─────────────────────────────────────────────────────┤
│  Documentation:                                     │
│    cd documentation                                 │
│    Read: START_HERE.md                             │
└─────────────────────────────────────────────────────┘
```

---

## ✅ Checklist

Before reorganizing:
- [ ] Current directory is: `claude-screen_monitor/`
- [ ] All files present (use FILE_INDEX.md to verify)
- [ ] Backup created (optional but recommended)

After reorganizing:
- [ ] All 4 subdirectories created
- [ ] Files copied to correct locations
- [ ] README files created in each directory
- [ ] Can navigate to each directory
- [ ] Original files preserved (or backed up)

Testing:
- [ ] Claude version runs successfully
- [ ] Gemini version runs successfully
- [ ] Documentation accessible
- [ ] Shared utilities work

---

## 🎉 You're Ready!

Run the reorganization script now:

```powershell
.\reorganize_project.ps1
```

Then navigate to your preferred version and start monitoring!

---

**Questions?** See `documentation/START_HERE.md` for full overview.

**Comparison?** See `documentation/COMPARISON.md` for Claude vs Gemini.
