@echo off
echo Setting up Restaurant Inventory Prediction Project...
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed or not in PATH.
    echo Please install Python 3.8+ from https://python.org
    pause
    exit /b 1
)

echo Python found. Installing dependencies...
pip install -r requirements.txt

if errorlevel 1 (
    echo Error installing dependencies. Please check your internet connection.
    pause
    exit /b 1
)

echo.
echo Setup complete! You can now run the project using run_project.bat
pause