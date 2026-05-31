@echo off
REM AllHackingTools Windows Launcher
REM This script automatically runs AllHackingTools on Windows

:start
cls
color 0A

echo.
echo ╔════════════════════════════════════════════════════════════════╗
echo ║                                                                ║
echo ║           All Hacking Tools - Windows Edition                 ║
echo ║               Initializing Environment...                     ║
echo ║                                                                ║
echo ╚════════════════════════════════════════════════════════════════╝
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python is not installed or not in PATH!
    echo.
    echo Please install Python from: https://www.python.org/downloads/
    echo Make sure to check "Add Python to PATH" during installation!
    echo.
    pause
    exit /b 1
)

echo [OK] Python found: 
python --version
echo.

REM Check if pip is available
pip --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] pip is not installed!
    pause
    exit /b 1
)

echo [OK] pip found
echo.

REM Check and install requirements if not already installed
echo [INFO] Checking dependencies...
pip show requests >nul 2>&1
if errorlevel 1 (
    echo [INSTALLING] Installing required packages...
    echo This may take a few minutes...
    echo.
    pip install -r requirements.txt
    if errorlevel 1 (
        echo [ERROR] Failed to install dependencies!
        echo Make sure you have an active internet connection
        pause
        exit /b 1
    )
)

echo.
echo [OK] All dependencies are installed!
echo.

REM Get the directory where this batch file is located
cd /d "%~dp0"

REM Run the main menu
echo [STARTING] Launching AllHackingTools...
echo.
timeout /t 2 /nobreak
python MainMenu.py

REM If the program exits, ask to restart
if errorlevel 1 (
    echo.
    echo [INFO] AllHackingTools exited with an error
    echo.
    pause
) else (
    echo.
    echo [INFO] AllHackingTools has been closed
    echo.
    pause
)

:end
