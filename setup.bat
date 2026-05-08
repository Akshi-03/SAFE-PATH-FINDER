@echo off
REM Safe Finder Path - Quick Setup Script for Windows

echo.
echo ===================================
echo Safe Finder Path - Setup Script
echo ===================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo ERROR: Python is not installed or not in PATH
    echo Please install Python 3.7+ from https://www.python.org/
    pause
    exit /b 1
)

echo [1/5] Python found! Creating virtual environment...
if not exist ".venv" (
    python -m venv .venv
    echo Virtual environment created.
) else (
    echo Virtual environment already exists.
)

echo [2/5] Activating virtual environment...
call .venv\Scripts\activate.bat

echo [3/5] Installing dependencies...
pip install -r requirements.txt

echo [4/5] Checking for data files...
if not exist "safety_data_updated.csv" (
    echo WARNING: safety_data_updated.csv not found!
)
if not exist "area_to_pin_mapping.json" (
    echo WARNING: area_to_pin_mapping.json not found!
)
if not exist "all_pincode_paths.json" (
    echo WARNING: all_pincode_paths.json not found!
)

echo [5/5] Creating templates folder if needed...
if not exist "templates" (
    mkdir templates
    echo Templates folder created. Moving HTML files...
    for %%f in (*.html) do (
        if not "%%f"=="error.html" move "%%f" templates\ >nul 2>&1
    )
)

echo.
echo ===================================
echo Setup Complete!
echo ===================================
echo.
echo To start the web application, run:
echo   python web_app.py
echo.
echo Then open your browser to:
echo   http://localhost:5000
echo.
pause
