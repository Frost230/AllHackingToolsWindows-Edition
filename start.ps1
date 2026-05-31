# AllHackingTools Windows Launcher (PowerShell)
# Run as: powershell -ExecutionPolicy Bypass -File start.ps1

Clear-Host

Write-Host "`n" -ForegroundColor White
Write-Host "╔════════════════════════════════════════════════════════════════╗" -ForegroundColor Cyan
Write-Host "║                                                                ║" -ForegroundColor Cyan
Write-Host "║           All Hacking Tools - Windows Edition                 ║" -ForegroundColor Cyan
Write-Host "║               Initializing Environment...                     ║" -ForegroundColor Cyan
Write-Host "║                                                                ║" -ForegroundColor Cyan
Write-Host "╚════════════════════════════════════════════════════════════════╝" -ForegroundColor Cyan
Write-Host "`n"

# Check if Python is installed
$pythonCheck = $null
try {
    $pythonCheck = python --version 2>&1
    Write-Host "[OK] Python found: $pythonCheck" -ForegroundColor Green
} catch {
    Write-Host "[ERROR] Python is not installed or not in PATH!" -ForegroundColor Red
    Write-Host "Please install Python from: https://www.python.org/downloads/" -ForegroundColor Yellow
    Write-Host "Make sure to check 'Add Python to PATH' during installation!" -ForegroundColor Yellow
    Read-Host "Press Enter to exit"
    exit 1
}

Write-Host ""

# Check if pip is available
try {
    $pipCheck = pip --version 2>&1
    Write-Host "[OK] pip found: $pipCheck" -ForegroundColor Green
} catch {
    Write-Host "[ERROR] pip is not installed!" -ForegroundColor Red
    Read-Host "Press Enter to exit"
    exit 1
}

Write-Host "`n"

# Check and install requirements
Write-Host "[INFO] Checking dependencies..." -ForegroundColor Cyan

try {
    $checkRequests = pip show requests 2>&1 | Out-Null
    Write-Host "[OK] Dependencies already installed" -ForegroundColor Green
} catch {
    Write-Host "[INSTALLING] Installing required packages..." -ForegroundColor Yellow
    Write-Host "This may take a few minutes..." -ForegroundColor Yellow
    Write-Host ""
    
    $ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
    $reqFile = Join-Path $ScriptDir "requirements.txt"
    
    if (Test-Path $reqFile) {
        pip install -r $reqFile
        if ($LASTEXITCODE -ne 0) {
            Write-Host "[ERROR] Failed to install dependencies!" -ForegroundColor Red
            Write-Host "Make sure you have an active internet connection" -ForegroundColor Yellow
            Read-Host "Press Enter to exit"
            exit 1
        }
    } else {
        Write-Host "[WARNING] requirements.txt not found!" -ForegroundColor Yellow
    }
}

Write-Host "`n"
Write-Host "[OK] All dependencies are ready!" -ForegroundColor Green
Write-Host "`n"

# Get current directory
$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $ScriptDir

# Run the main menu
Write-Host "[STARTING] Launching AllHackingTools..." -ForegroundColor Cyan
Write-Host ""

Start-Sleep -Seconds 2

python MainMenu.py

Write-Host "`n"
Write-Host "[INFO] AllHackingTools has been closed" -ForegroundColor Yellow
Write-Host ""

Read-Host "Press Enter to exit"
