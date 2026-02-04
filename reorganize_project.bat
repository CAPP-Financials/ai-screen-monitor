@echo off
REM reorganize_project.bat
REM Batch script to reorganize the project

echo ========================================
echo Project Reorganization Script
echo ========================================
echo.

echo [1/5] Creating directory structure...
mkdir claude-version 2>nul
mkdir gemini-voice-version 2>nul
mkdir shared 2>nul
mkdir documentation 2>nul
echo   Done!

echo.
echo [2/5] Copying Claude files...
copy screen_monitor.py claude-version\ >nul 2>&1
copy config.py claude-version\ >nul 2>&1
copy requirements.txt claude-version\ >nul 2>&1
copy run_screen_monitor.ps1 claude-version\ >nul 2>&1
echo   Done!

echo.
echo [3/5] Copying Gemini files...
copy screen_monitor_gemini.py gemini-voice-version\ >nul 2>&1
copy config_gemini.py gemini-voice-version\ >nul 2>&1
copy requirements_gemini.txt gemini-voice-version\ >nul 2>&1
copy run_gemini_voice.ps1 gemini-voice-version\ >nul 2>&1
echo   Done!

echo.
echo [4/5] Copying shared files...
copy utils.py shared\ >nul 2>&1
echo   Done!

echo.
echo [5/5] Copying documentation files...
copy README.md documentation\ >nul 2>&1
copy START_HERE.md documentation\ >nul 2>&1
copy COMPARISON.md documentation\ >nul 2>&1
copy GEMINI_VOICE_GUIDE.md documentation\ >nul 2>&1
copy FILE_INDEX.md documentation\ >nul 2>&1
copy SETUP_GUIDE.md documentation\ >nul 2>&1
copy QUICKSTART.md documentation\ >nul 2>&1
echo   Done!

echo.
echo ========================================
echo Creating README files...
echo ========================================
echo.

REM Create simple README files
echo # Claude Sonnet 4.5 Screen Monitor > claude-version\README.md
echo. >> claude-version\README.md
echo Quick Start: >> claude-version\README.md
echo   $env:ANTHROPIC_API_KEY="your-key" >> claude-version\README.md
echo   .\run_screen_monitor.ps1 >> claude-version\README.md
echo. >> claude-version\README.md
echo See: ../documentation/ for full docs >> claude-version\README.md

echo # Gemini Voice-Activated Screen Monitor > gemini-voice-version\README.md
echo. >> gemini-voice-version\README.md
echo Quick Start: >> gemini-voice-version\README.md
echo   $env:GOOGLE_API_KEY="your-key" >> gemini-voice-version\README.md
echo   .\run_gemini_voice.ps1 >> gemini-voice-version\README.md
echo   Say: "Let's go live with screen" >> gemini-voice-version\README.md
echo. >> gemini-voice-version\README.md
echo See: ../documentation/ for full docs >> gemini-voice-version\README.md

echo # Shared Utilities > shared\README.md
echo. >> shared\README.md
echo utils.py - Cost calculator and helpers >> shared\README.md
echo. >> shared\README.md
echo Run: python utils.py >> shared\README.md

echo # Documentation > documentation\README.md
echo. >> documentation\README.md
echo Start with START_HERE.md >> documentation\README.md

echo   Done!

echo.
echo ========================================
echo Reorganization Complete!
echo ========================================
echo.
echo New Structure:
echo   claude-version/          (Claude Sonnet 4.5)
echo   gemini-voice-version/    (Gemini 2.0 + Voice)
echo   shared/                  (Common utilities)
echo   documentation/           (All guides)
echo.
echo Next: Navigate to your preferred version and read README.md
echo.
pause
