# run_gemini_voice.ps1
# PowerShell script to run Gemini Screen Monitor with Voice Activation

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Gemini 2.0 Voice-Activated Screen Monitor" -ForegroundColor Cyan
Write-Host "========================================`n" -ForegroundColor Cyan

# Check if Python is installed
Write-Host "[1/7] Checking Python installation..." -ForegroundColor Yellow
try {
    $pythonVersion = python --version 2>&1
    Write-Host "✓ $pythonVersion" -ForegroundColor Green
} catch {
    Write-Host "✗ ERROR: Python is not installed or not in PATH!" -ForegroundColor Red
    Write-Host "Please install Python from https://www.python.org/" -ForegroundColor Red
    pause
    exit 1
}

# Check Tesseract installation
Write-Host "`n[2/7] Checking Tesseract OCR installation..." -ForegroundColor Yellow
try {
    $tesseractVersion = tesseract --version 2>&1 | Select-Object -First 1
    Write-Host "✓ $tesseractVersion" -ForegroundColor Green
} catch {
    Write-Host "⚠ WARNING: Tesseract OCR not found" -ForegroundColor Yellow
    Write-Host "  OCR features will be disabled" -ForegroundColor Yellow
}

# Check PyAudio (required for voice)
Write-Host "`n[3/7] Checking audio system..." -ForegroundColor Yellow
Write-Host "  This will be verified after dependencies are installed" -ForegroundColor Gray

# Create virtual environment
Write-Host "`n[4/7] Setting up virtual environment..." -ForegroundColor Yellow
if (-not (Test-Path "venv")) {
    Write-Host "Creating virtual environment..." -ForegroundColor Gray
    python -m venv venv
    if ($LASTEXITCODE -ne 0) {
        Write-Host "✗ ERROR: Failed to create virtual environment!" -ForegroundColor Red
        pause
        exit 1
    }
    Write-Host "✓ Virtual environment created" -ForegroundColor Green
} else {
    Write-Host "✓ Virtual environment already exists" -ForegroundColor Green
}

# Activate virtual environment
Write-Host "`n[5/7] Activating virtual environment..." -ForegroundColor Yellow
& ".\venv\Scripts\Activate.ps1"
if ($LASTEXITCODE -ne 0) {
    Write-Host "✗ ERROR: Failed to activate virtual environment!" -ForegroundColor Red
    Write-Host "Run: Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser" -ForegroundColor Yellow
    pause
    exit 1
}
Write-Host "✓ Virtual environment activated" -ForegroundColor Green

# Install dependencies
Write-Host "`n[6/7] Installing/updating dependencies..." -ForegroundColor Yellow
Write-Host "  Note: PyAudio installation may take a moment..." -ForegroundColor Gray
pip install -r requirements_gemini.txt --quiet --upgrade
if ($LASTEXITCODE -ne 0) {
    Write-Host "✗ ERROR: Failed to install dependencies!" -ForegroundColor Red
    Write-Host "`nIf PyAudio failed, you may need to install it manually:" -ForegroundColor Yellow
    Write-Host "  Download from: https://www.lfd.uci.edu/~gohlke/pythonlibs/#pyaudio" -ForegroundColor Cyan
    Write-Host "  Then: pip install PyAudio‑0.2.13‑cp312‑cp312‑win_amd64.whl" -ForegroundColor Cyan
    pause
    exit 1
}
Write-Host "✓ Dependencies installed" -ForegroundColor Green

# Check for API key
Write-Host "`n[7/7] Checking API key..." -ForegroundColor Yellow
if (-not $env:GOOGLE_API_KEY) {
    Write-Host "✗ ERROR: GOOGLE_API_KEY environment variable is not set!`n" -ForegroundColor Red
    Write-Host "Set it temporarily with:" -ForegroundColor Yellow
    Write-Host '  $env:GOOGLE_API_KEY="your-key-here"' -ForegroundColor Cyan
    Write-Host "`nGet your API key from: https://makersuite.google.com/app/apikey" -ForegroundColor Yellow
    pause
    exit 1
}
$maskedKey = $env:GOOGLE_API_KEY.Substring(0, [Math]::Min(10, $env:GOOGLE_API_KEY.Length)) + "..."
Write-Host "✓ API Key detected: $maskedKey" -ForegroundColor Green

# Run the monitor
Write-Host "`n========================================" -ForegroundColor Cyan
Write-Host "Starting Gemini Voice-Activated Monitor..." -ForegroundColor Cyan
Write-Host "========================================`n" -ForegroundColor Cyan

Write-Host "🎤 Voice Commands:" -ForegroundColor Green
Write-Host "   Activate:   'Let's go live with screen'" -ForegroundColor White
Write-Host "   Deactivate: 'Stop screen monitoring'" -ForegroundColor White
Write-Host "`n   Press Ctrl+C to exit completely`n" -ForegroundColor Gray

python screen_monitor_gemini.py

# Cleanup
Write-Host "`n========================================" -ForegroundColor Cyan
Write-Host "Monitor stopped" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
deactivate
