# reorganize_project.ps1
# PowerShell script to reorganize the project into separate directories

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Project Reorganization Script" -ForegroundColor Cyan
Write-Host "========================================`n" -ForegroundColor Cyan

# Get current directory
$baseDir = $PSScriptRoot

Write-Host "[1/5] Creating directory structure..." -ForegroundColor Yellow

# Create subdirectories
$directories = @(
    "claude-version",
    "gemini-voice-version",
    "shared",
    "documentation"
)

foreach ($dir in $directories) {
    $path = Join-Path $baseDir $dir
    if (-not (Test-Path $path)) {
        New-Item -ItemType Directory -Path $path | Out-Null
        Write-Host "  ✓ Created: $dir/" -ForegroundColor Green
    } else {
        Write-Host "  ✓ Already exists: $dir/" -ForegroundColor Gray
    }
}

Write-Host "`n[2/5] Moving Claude files..." -ForegroundColor Yellow

# Claude files
$claudeFiles = @(
    "screen_monitor.py",
    "config.py",
    "requirements.txt",
    "run_screen_monitor.ps1"
)

foreach ($file in $claudeFiles) {
    $src = Join-Path $baseDir $file
    $dst = Join-Path $baseDir "claude-version\$file"
    if (Test-Path $src) {
        Copy-Item -Path $src -Destination $dst -Force
        Write-Host "  ✓ Copied: $file → claude-version/" -ForegroundColor Green
    } else {
        Write-Host "  ⚠ Not found: $file" -ForegroundColor Yellow
    }
}

Write-Host "`n[3/5] Moving Gemini files..." -ForegroundColor Yellow

# Gemini files
$geminiFiles = @(
    "screen_monitor_gemini.py",
    "config_gemini.py",
    "requirements_gemini.txt",
    "run_gemini_voice.ps1"
)

foreach ($file in $geminiFiles) {
    $src = Join-Path $baseDir $file
    $dst = Join-Path $baseDir "gemini-voice-version\$file"
    if (Test-Path $src) {
        Copy-Item -Path $src -Destination $dst -Force
        Write-Host "  ✓ Copied: $file → gemini-voice-version/" -ForegroundColor Green
    } else {
        Write-Host "  ⚠ Not found: $file" -ForegroundColor Yellow
    }
}

Write-Host "`n[4/5] Moving shared files..." -ForegroundColor Yellow

# Shared files
$sharedFiles = @(
    "utils.py"
)

foreach ($file in $sharedFiles) {
    $src = Join-Path $baseDir $file
    $dst = Join-Path $baseDir "shared\$file"
    if (Test-Path $src) {
        Copy-Item -Path $src -Destination $dst -Force
        Write-Host "  ✓ Copied: $file → shared/" -ForegroundColor Green
    } else {
        Write-Host "  ⚠ Not found: $file" -ForegroundColor Yellow
    }
}

Write-Host "`n[5/5] Moving documentation files..." -ForegroundColor Yellow

# Documentation files
$docFiles = @(
    "README.md",
    "START_HERE.md",
    "COMPARISON.md",
    "GEMINI_VOICE_GUIDE.md",
    "FILE_INDEX.md",
    "SETUP_GUIDE.md",
    "QUICKSTART.md"
)

foreach ($file in $docFiles) {
    $src = Join-Path $baseDir $file
    $dst = Join-Path $baseDir "documentation\$file"
    if (Test-Path $src) {
        Copy-Item -Path $src -Destination $dst -Force
        Write-Host "  ✓ Copied: $file → documentation/" -ForegroundColor Green
    } else {
        Write-Host "  ⚠ Not found (skipping): $file" -ForegroundColor Gray
    }
}

Write-Host "`n========================================" -ForegroundColor Cyan
Write-Host "Creating README files..." -ForegroundColor Cyan
Write-Host "========================================`n" -ForegroundColor Cyan

# Create Claude README
$claudeReadme = @"
# Claude Sonnet 4.5 Screen Monitor

## Quick Start

``````powershell
# Set API key
`$env:ANTHROPIC_API_KEY="sk-ant-your-key-here"

# Run
.\run_screen_monitor.ps1
``````

## Files
- screen_monitor.py - Main application
- config.py - Configuration
- requirements.txt - Dependencies
- run_screen_monitor.ps1 - Launcher

## Cost (with 95% filtering)
- 1 FPS: `$124/month
- 3 FPS: `$371/month
- 5 FPS: `$618/month

## Documentation
See: ../documentation/

## Shared Utilities
Uses: ../shared/utils.py
"@

$claudeReadme | Out-File -FilePath (Join-Path $baseDir "claude-version\README.md") -Encoding UTF8
Write-Host "  ✓ Created: claude-version/README.md" -ForegroundColor Green

# Create Gemini README
$geminiReadme = @"
# Gemini 2.0 Flash Voice-Activated Screen Monitor

## Quick Start

``````powershell
# Set API key (FREE tier available!)
`$env:GOOGLE_API_KEY="your-google-key-here"

# Run
.\run_gemini_voice.ps1

# Say: "Let's go live with screen" 🎤
``````

## Files
- screen_monitor_gemini.py - Main application with voice
- config_gemini.py - Configuration with voice settings
- requirements_gemini.txt - Dependencies (includes voice)
- run_gemini_voice.ps1 - Launcher

## Cost (97% cheaper than Claude!)
- 1 FPS: `$2.86/month
- 3 FPS: `$8.55/month
- 5 FPS: `$14.25/month

## Voice Commands
- Activate: "Let's go live with screen"
- Pause: "Stop screen monitoring"
- Exit: Ctrl+C

## Documentation
See: ../documentation/GEMINI_VOICE_GUIDE.md

## Shared Utilities
Uses: ../shared/utils.py
"@

$geminiReadme | Out-File -FilePath (Join-Path $baseDir "gemini-voice-version\README.md") -Encoding UTF8
Write-Host "  ✓ Created: gemini-voice-version/README.md" -ForegroundColor Green

# Create Shared README
$sharedReadme = @"
# Shared Utilities

## Files
- utils.py - Cost estimation and helper functions

## Usage
Both Claude and Gemini versions use these utilities.

Run cost calculator:
``````powershell
python utils.py
``````

## Versions
- Claude: ../claude-version/
- Gemini: ../gemini-voice-version/
"@

$sharedReadme | Out-File -FilePath (Join-Path $baseDir "shared\README.md") -Encoding UTF8
Write-Host "  ✓ Created: shared/README.md" -ForegroundColor Green

# Create Documentation README
$docsReadme = @"
# Documentation

## Start Here
1. START_HERE.md - Complete overview (read first!)
2. README.md - Master guide
3. COMPARISON.md - Claude vs Gemini comparison

## Setup Guides
- GEMINI_VOICE_GUIDE.md - Gemini voice setup
- QUICKSTART.md - Claude quick start
- SETUP_GUIDE.md - General installation
- FILE_INDEX.md - File reference

## Versions
- Claude: ../claude-version/
- Gemini: ../gemini-voice-version/
- Shared: ../shared/
"@

$docsReadme | Out-File -FilePath (Join-Path $baseDir "documentation\README.md") -Encoding UTF8
Write-Host "  ✓ Created: documentation/README.md" -ForegroundColor Green

# Create master project README
$projectReadme = @"
# AI Screen Monitor - Organized Project Structure

## 📁 Directory Structure

``````
claude-screen_monitor/
├── claude-version/          # Claude Sonnet 4.5 implementation
├── gemini-voice-version/    # Gemini 2.0 + Voice implementation
├── shared/                  # Common utilities
├── documentation/           # All guides and documentation
└── README.md               # This file
``````

## 🚀 Quick Start

### Gemini Voice Version (Recommended - 97% cheaper!)
``````powershell
cd gemini-voice-version
`$env:GOOGLE_API_KEY="your-key"
.\run_gemini_voice.ps1
# Say: "Let's go live with screen"
``````

### Claude Version
``````powershell
cd claude-version
`$env:ANTHROPIC_API_KEY="sk-ant-your-key"
.\run_screen_monitor.ps1
``````

## 📚 Documentation
All guides are in: **documentation/**

Start with: **documentation/START_HERE.md**

## 💰 Cost Comparison (3 FPS)
- Gemini: `$8.55/month
- Claude: `$371/month

**Gemini is 43x cheaper!**

## 🎯 Which Version?
- **Low cost + voice control** → gemini-voice-version/
- **Best quality** → claude-version/
- **Learning both** → Try both!

See: **documentation/COMPARISON.md** for detailed comparison.
"@

$projectReadme | Out-File -FilePath (Join-Path $baseDir "PROJECT_README.md") -Encoding UTF8
Write-Host "  ✓ Created: PROJECT_README.md" -ForegroundColor Green

Write-Host "`n========================================" -ForegroundColor Cyan
Write-Host "✅ REORGANIZATION COMPLETE!" -ForegroundColor Green
Write-Host "========================================`n" -ForegroundColor Cyan

Write-Host "📁 New Structure:" -ForegroundColor Yellow
Write-Host "  claude-screen_monitor/"
Write-Host "  ├── claude-version/          (Claude Sonnet 4.5)"
Write-Host "  ├── gemini-voice-version/    (Gemini 2.0 + Voice)"
Write-Host "  ├── shared/                  (Common utilities)"
Write-Host "  ├── documentation/           (All guides)"
Write-Host "  └── PROJECT_README.md        (This overview)"

Write-Host "`n🎯 Next Steps:" -ForegroundColor Yellow
Write-Host "  1. Navigate to: claude-version/ or gemini-voice-version/"
Write-Host "  2. Read the README.md in that folder"
Write-Host "  3. Run the launcher script"

Write-Host "`n📚 Documentation:" -ForegroundColor Yellow
Write-Host "  See: documentation/START_HERE.md"

Write-Host "`n✨ Original files are preserved in the root directory" -ForegroundColor Cyan
Write-Host "   (You can safely delete them after verifying the new structure)"
Write-Host ""
