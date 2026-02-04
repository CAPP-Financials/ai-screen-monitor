# cleanup_after_reorganization.ps1
# PowerShell script to safely delete duplicate files from root after reorganization

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Cleanup Script - Remove Duplicates" -ForegroundColor Cyan
Write-Host "========================================`n" -ForegroundColor Cyan

# Get current directory
$baseDir = $PSScriptRoot

Write-Host "⚠️  WARNING: This will DELETE files from the root directory!" -ForegroundColor Yellow
Write-Host "   Original files have been copied to subdirectories." -ForegroundColor Yellow
Write-Host ""
Write-Host "Files will be deleted ONLY if subdirectories exist and contain copies." -ForegroundColor Gray
Write-Host ""

# Check if reorganization has been done
$requiredDirs = @("claude-version", "gemini-voice-version", "shared", "documentation")
$allDirsExist = $true

foreach ($dir in $requiredDirs) {
    $path = Join-Path $baseDir $dir
    if (-not (Test-Path $path)) {
        Write-Host "❌ ERROR: Directory '$dir' not found!" -ForegroundColor Red
        Write-Host "   Please run reorganization script first." -ForegroundColor Red
        $allDirsExist = $false
    }
}

if (-not $allDirsExist) {
    Write-Host "`n⚠️  Reorganization not complete. Exiting..." -ForegroundColor Yellow
    pause
    exit 1
}

Write-Host "✓ All required directories found" -ForegroundColor Green
Write-Host ""

# Ask for confirmation
Write-Host "Do you want to proceed with cleanup? (Y/N): " -NoNewline -ForegroundColor Yellow
$confirmation = Read-Host

if ($confirmation -ne 'Y' -and $confirmation -ne 'y') {
    Write-Host "`nCleanup cancelled." -ForegroundColor Gray
    exit 0
}

Write-Host ""
Write-Host "[1/4] Deleting Claude duplicate files..." -ForegroundColor Yellow

# Files to delete (Claude version)
$claudeFiles = @(
    "screen_monitor.py",
    "config.py",
    "requirements.txt"
)

foreach ($file in $claudeFiles) {
    $rootFile = Join-Path $baseDir $file
    $targetFile = Join-Path $baseDir "claude-version\$file"
    
    if ((Test-Path $rootFile) -and (Test-Path $targetFile)) {
        Remove-Item -Path $rootFile -Force
        Write-Host "  ✓ Deleted: $file" -ForegroundColor Green
    } else {
        Write-Host "  ⚠ Skipped: $file (not found in both locations)" -ForegroundColor Gray
    }
}

# Keep run_screen_monitor.ps1 in root for convenience (optional)
# Uncomment next lines to delete it too
# $file = "run_screen_monitor.ps1"
# $rootFile = Join-Path $baseDir $file
# if (Test-Path $rootFile) {
#     Remove-Item -Path $rootFile -Force
#     Write-Host "  ✓ Deleted: $file" -ForegroundColor Green
# }

Write-Host "`n[2/4] Deleting Gemini duplicate files..." -ForegroundColor Yellow

# Files to delete (Gemini version)
$geminiFiles = @(
    "screen_monitor_gemini.py",
    "config_gemini.py",
    "requirements_gemini.txt"
)

foreach ($file in $geminiFiles) {
    $rootFile = Join-Path $baseDir $file
    $targetFile = Join-Path $baseDir "gemini-voice-version\$file"
    
    if ((Test-Path $rootFile) -and (Test-Path $targetFile)) {
        Remove-Item -Path $rootFile -Force
        Write-Host "  ✓ Deleted: $file" -ForegroundColor Green
    } else {
        Write-Host "  ⚠ Skipped: $file (not found in both locations)" -ForegroundColor Gray
    }
}

# Keep run_gemini_voice.ps1 in root for convenience (optional)
# Uncomment next lines to delete it too
# $file = "run_gemini_voice.ps1"
# $rootFile = Join-Path $baseDir $file
# if (Test-Path $rootFile) {
#     Remove-Item -Path $rootFile -Force
#     Write-Host "  ✓ Deleted: $file" -ForegroundColor Green
# }

Write-Host "`n[3/4] Deleting shared duplicate files..." -ForegroundColor Yellow

# Files to delete (Shared)
$sharedFiles = @(
    "utils.py"
)

foreach ($file in $sharedFiles) {
    $rootFile = Join-Path $baseDir $file
    $targetFile = Join-Path $baseDir "shared\$file"
    
    if ((Test-Path $rootFile) -and (Test-Path $targetFile)) {
        Remove-Item -Path $rootFile -Force
        Write-Host "  ✓ Deleted: $file" -ForegroundColor Green
    } else {
        Write-Host "  ⚠ Skipped: $file (not found in both locations)" -ForegroundColor Gray
    }
}

Write-Host "`n[4/4] Deleting documentation duplicate files..." -ForegroundColor Yellow

# Files to delete (Documentation)
$docFiles = @(
    "COMPARISON.md",
    "GEMINI_VOICE_GUIDE.md",
    "FILE_INDEX.md",
    "SETUP_GUIDE.md",
    "QUICKSTART.md"
)

foreach ($file in $docFiles) {
    $rootFile = Join-Path $baseDir $file
    $targetFile = Join-Path $baseDir "documentation\$file"
    
    if ((Test-Path $rootFile) -and (Test-Path $targetFile)) {
        Remove-Item -Path $rootFile -Force
        Write-Host "  ✓ Deleted: $file" -ForegroundColor Green
    } else {
        Write-Host "  ⚠ Skipped: $file (not found in both locations)" -ForegroundColor Gray
    }
}

# Keep these important files in root
Write-Host "`nℹ️  Keeping in root directory:" -ForegroundColor Cyan
Write-Host "  • README.md (master overview)" -ForegroundColor Gray
Write-Host "  • START_HERE.md (quick start guide)" -ForegroundColor Gray
Write-Host "  • REORGANIZATION_GUIDE.md (this guide)" -ForegroundColor Gray
Write-Host "  • QUICK_REORGANIZE.md (quick reference)" -ForegroundColor Gray
Write-Host "  • reorganize*.ps1/bat/py (reorganization scripts)" -ForegroundColor Gray
Write-Host "  • run_*.ps1 (launcher scripts - optional, can delete manually)" -ForegroundColor Gray

Write-Host "`n========================================" -ForegroundColor Cyan
Write-Host "✅ CLEANUP COMPLETE!" -ForegroundColor Green
Write-Host "========================================`n" -ForegroundColor Cyan

Write-Host "📁 Root directory is now clean!" -ForegroundColor Yellow
Write-Host "📂 All duplicates removed from root" -ForegroundColor Yellow
Write-Host "📚 Files organized in subdirectories:" -ForegroundColor Yellow
Write-Host "   • claude-version/" -ForegroundColor White
Write-Host "   • gemini-voice-version/" -ForegroundColor White
Write-Host "   • shared/" -ForegroundColor White
Write-Host "   • documentation/" -ForegroundColor White

Write-Host "`n🎯 Next Steps:" -ForegroundColor Yellow
Write-Host "  1. Navigate to: claude-version/ or gemini-voice-version/" -ForegroundColor White
Write-Host "  2. Read README.md in that folder" -ForegroundColor White
Write-Host "  3. Run the launcher script" -ForegroundColor White

Write-Host "`nℹ️  You can manually delete launcher scripts from root if desired:" -ForegroundColor Cyan
Write-Host "   • run_screen_monitor.ps1" -ForegroundColor Gray
Write-Host "   • run_gemini_voice.ps1" -ForegroundColor Gray
Write-Host "   (These are now in their respective subdirectories)" -ForegroundColor Gray

Write-Host ""
pause
