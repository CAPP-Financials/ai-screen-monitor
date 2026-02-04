# reorganize_and_cleanup.ps1
# All-in-one script: Reorganize + Cleanup in one step!

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "All-in-One: Reorganize + Cleanup" -ForegroundColor Cyan
Write-Host "========================================`n" -ForegroundColor Cyan

Write-Host "This script will:" -ForegroundColor Yellow
Write-Host "  1. Create subdirectories (claude-version, gemini-voice-version, shared, documentation)" -ForegroundColor White
Write-Host "  2. Copy files to organized locations" -ForegroundColor White
Write-Host "  3. Create README files in each directory" -ForegroundColor White
Write-Host "  4. Delete duplicate files from root directory" -ForegroundColor White
Write-Host ""

Write-Host "⚠️  WARNING: This will DELETE original files from root!" -ForegroundColor Red
Write-Host "   (Files will be copied to subdirectories first)" -ForegroundColor Yellow
Write-Host ""

$confirmation = Read-Host "Proceed with reorganization and cleanup? (Y/N)"
if ($confirmation -ne 'Y' -and $confirmation -ne 'y') {
    Write-Host "`nOperation cancelled." -ForegroundColor Gray
    exit 0
}

$baseDir = $PSScriptRoot

# STEP 1: REORGANIZATION
Write-Host "`n========================================" -ForegroundColor Cyan
Write-Host "STEP 1: REORGANIZATION" -ForegroundColor Cyan
Write-Host "========================================`n" -ForegroundColor Cyan

Write-Host "[1/5] Creating directories..." -ForegroundColor Yellow
$directories = @("claude-version", "gemini-voice-version", "shared", "documentation")
foreach ($dir in $directories) {
    $path = Join-Path $baseDir $dir
    if (-not (Test-Path $path)) {
        New-Item -ItemType Directory -Path $path | Out-Null
        Write-Host "  ✓ Created: $dir/" -ForegroundColor Green
    } else {
        Write-Host "  ✓ Exists: $dir/" -ForegroundColor Gray
    }
}

Write-Host "`n[2/5] Copying Claude files..." -ForegroundColor Yellow
$claudeFiles = @("screen_monitor.py", "config.py", "requirements.txt", "run_screen_monitor.ps1")
foreach ($file in $claudeFiles) {
    $src = Join-Path $baseDir $file
    $dst = Join-Path $baseDir "claude-version\$file"
    if (Test-Path $src) {
        Copy-Item -Path $src -Destination $dst -Force
        Write-Host "  ✓ Copied: $file" -ForegroundColor Green
    }
}

Write-Host "`n[3/5] Copying Gemini files..." -ForegroundColor Yellow
$geminiFiles = @("screen_monitor_gemini.py", "config_gemini.py", "requirements_gemini.txt", "run_gemini_voice.ps1")
foreach ($file in $geminiFiles) {
    $src = Join-Path $baseDir $file
    $dst = Join-Path $baseDir "gemini-voice-version\$file"
    if (Test-Path $src) {
        Copy-Item -Path $src -Destination $dst -Force
        Write-Host "  ✓ Copied: $file" -ForegroundColor Green
    }
}

Write-Host "`n[4/5] Copying shared files..." -ForegroundColor Yellow
Copy-Item (Join-Path $baseDir "utils.py") (Join-Path $baseDir "shared\utils.py") -Force
Write-Host "  ✓ Copied: utils.py" -ForegroundColor Green

Write-Host "`n[5/5] Copying documentation..." -ForegroundColor Yellow
$docFiles = @("README.md", "START_HERE.md", "COMPARISON.md", "GEMINI_VOICE_GUIDE.md", "FILE_INDEX.md", "SETUP_GUIDE.md")
foreach ($file in $docFiles) {
    $src = Join-Path $baseDir $file
    $dst = Join-Path $baseDir "documentation\$file"
    if (Test-Path $src) {
        Copy-Item -Path $src -Destination $dst -Force
        Write-Host "  ✓ Copied: $file" -ForegroundColor Green
    }
}

# Create README files (abbreviated versions)
Write-Host "`nCreating directory README files..." -ForegroundColor Yellow

"# Claude Sonnet 4.5`n`nRun: .\run_screen_monitor.ps1`nDocs: ../documentation/" | 
    Out-File (Join-Path $baseDir "claude-version\README.md")

"# Gemini 2.0 Voice`n`nRun: .\run_gemini_voice.ps1`nSay: 'Let's go live with screen'`nDocs: ../documentation/" | 
    Out-File (Join-Path $baseDir "gemini-voice-version\README.md")

"# Shared Utilities`n`nutils.py - Cost calculator" | 
    Out-File (Join-Path $baseDir "shared\README.md")

"# Documentation`n`nStart with START_HERE.md" | 
    Out-File (Join-Path $baseDir "documentation\README.md")

Write-Host "  ✓ Created README files" -ForegroundColor Green

# STEP 2: CLEANUP
Write-Host "`n========================================" -ForegroundColor Cyan
Write-Host "STEP 2: CLEANUP" -ForegroundColor Cyan
Write-Host "========================================`n" -ForegroundColor Cyan

Write-Host "[1/4] Deleting Claude duplicate files..." -ForegroundColor Yellow
foreach ($file in @("screen_monitor.py", "config.py", "requirements.txt")) {
    $path = Join-Path $baseDir $file
    if (Test-Path $path) {
        Remove-Item $path -Force
        Write-Host "  ✓ Deleted: $file" -ForegroundColor Green
    }
}

Write-Host "`n[2/4] Deleting Gemini duplicate files..." -ForegroundColor Yellow
foreach ($file in @("screen_monitor_gemini.py", "config_gemini.py", "requirements_gemini.txt")) {
    $path = Join-Path $baseDir $file
    if (Test-Path $path) {
        Remove-Item $path -Force
        Write-Host "  ✓ Deleted: $file" -ForegroundColor Green
    }
}

Write-Host "`n[3/4] Deleting shared duplicates..." -ForegroundColor Yellow
$path = Join-Path $baseDir "utils.py"
if (Test-Path $path) {
    Remove-Item $path -Force
    Write-Host "  ✓ Deleted: utils.py" -ForegroundColor Green
}

Write-Host "`n[4/4] Deleting documentation duplicates..." -ForegroundColor Yellow
foreach ($file in @("COMPARISON.md", "GEMINI_VOICE_GUIDE.md", "FILE_INDEX.md", "SETUP_GUIDE.md")) {
    $path = Join-Path $baseDir $file
    if (Test-Path $path) {
        Remove-Item $path -Force
        Write-Host "  ✓ Deleted: $file" -ForegroundColor Green
    }
}

# FINAL SUMMARY
Write-Host "`n========================================" -ForegroundColor Cyan
Write-Host "✅ COMPLETE! PROJECT REORGANIZED & CLEANED" -ForegroundColor Green
Write-Host "========================================`n" -ForegroundColor Cyan

Write-Host "📁 New Structure:" -ForegroundColor Yellow
Write-Host "  claude-version/          ← Claude Sonnet 4.5"
Write-Host "  gemini-voice-version/    ← Gemini 2.0 + Voice"
Write-Host "  shared/                  ← Common utilities"
Write-Host "  documentation/           ← All guides"

Write-Host "`n✨ Root directory cleaned!" -ForegroundColor Green
Write-Host "   Kept: README.md, START_HERE.md, scripts"

Write-Host "`n🎯 Next Steps:" -ForegroundColor Yellow
Write-Host "  1. Navigate to your version:"
Write-Host "     cd claude-version       (Claude)"
Write-Host "     cd gemini-voice-version (Gemini + Voice)"
Write-Host ""
Write-Host "  2. Read the README.md"
Write-Host ""
Write-Host "  3. Set API key:"
Write-Host "     `$env:ANTHROPIC_API_KEY='...' (Claude)"
Write-Host "     `$env:GOOGLE_API_KEY='...'    (Gemini)"
Write-Host ""
Write-Host "  4. Run launcher script:"
Write-Host "     .\run_screen_monitor.ps1      (Claude)"
Write-Host "     .\run_gemini_voice.ps1        (Gemini)"
Write-Host ""

Write-Host "📚 Documentation: documentation/START_HERE.md" -ForegroundColor Cyan
Write-Host ""
pause
