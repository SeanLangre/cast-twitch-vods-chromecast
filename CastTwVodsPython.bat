@echo off
:: -----------------------------
:: Batch file to run CastTwVods in venv
:: -----------------------------

:: Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python is not installed or not in PATH.
    pause
    exit /b
)

:: Create virtual environment if it doesn't exist
if not exist ".venv" (
    python -m venv .venv
)

:: Activate virtual environment
call .venv\Scripts\activate.bat

:: Upgrade pip and install requirements
python -m pip install --upgrade pip
pip install -r requirements.txt

:: Run the Python script
python CastTwVods.py

:: Deactivate virtual environment
deactivate
pause
