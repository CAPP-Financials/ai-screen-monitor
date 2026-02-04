@echo off
REM cleanup_after_reorganization.bat
REM Batch script to delete duplicate files after reorganization

echo ========================================
echo Cleanup Script - Remove Duplicates
echo ========================================
echo.

echo WARNING: This will DELETE files from the root directory!
echo Original files have been copied to subdirectories.
echo.
pause

echo.
echo [1/4] Checking reorganization...
if not exist "claude-version\" (
    echo ERROR: claude-version\ not found!
    echo Please run reorganization script first.
    pause
    exit /b 1
)
if not exist "gemini-voice-version\" (
    echo ERROR: gemini-voice-version\ not found!
    echo Please run reorganization script first.
    pause
    exit /b 1
)
if not exist "shared\" (
    echo ERROR: shared\ not found!
    echo Please run reorganization script first.
    pause
    exit /b 1
)
if not exist "documentation\" (
    echo ERROR: documentation\ not found!
    echo Please run reorganization script first.
    pause
    exit /b 1
)
echo   All directories found!

echo.
echo [2/4] Deleting Claude duplicate files...
if exist "screen_monitor.py" del /f /q "screen_monitor.py" && echo   Deleted: screen_monitor.py
if exist "config.py" del /f /q "config.py" && echo   Deleted: config.py
if exist "requirements.txt" del /f /q "requirements.txt" && echo   Deleted: requirements.txt

echo.
echo [3/4] Deleting Gemini duplicate files...
if exist "screen_monitor_gemini.py" del /f /q "screen_monitor_gemini.py" && echo   Deleted: screen_monitor_gemini.py
if exist "config_gemini.py" del /f /q "config_gemini.py" && echo   Deleted: config_gemini.py
if exist "requirements_gemini.txt" del /f /q "requirements_gemini.txt" && echo   Deleted: requirements_gemini.txt

echo.
echo [4/4] Deleting shared files...
if exist "utils.py" del /f /q "utils.py" && echo   Deleted: utils.py

echo.
echo [5/5] Deleting documentation files...
if exist "COMPARISON.md" del /f /q "COMPARISON.md" && echo   Deleted: COMPARISON.md
if exist "GEMINI_VOICE_GUIDE.md" del /f /q "GEMINI_VOICE_GUIDE.md" && echo   Deleted: GEMINI_VOICE_GUIDE.md
if exist "FILE_INDEX.md" del /f /q "FILE_INDEX.md" && echo   Deleted: FILE_INDEX.md
if exist "SETUP_GUIDE.md" del /f /q "SETUP_GUIDE.md" && echo   Deleted: SETUP_GUIDE.md
if exist "QUICKSTART.md" del /f /q "QUICKSTART.md" && echo   Deleted: QUICKSTART.md

echo.
echo ========================================
echo Cleanup Complete!
echo ========================================
echo.
echo Root directory is now clean!
echo Files organized in subdirectories:
echo   - claude-version/
echo   - gemini-voice-version/
echo   - shared/
echo   - documentation/
echo.
echo Kept in root:
echo   - README.md
echo   - START_HERE.md
echo   - Reorganization scripts
echo.
pause
