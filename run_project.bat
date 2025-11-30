@echo off
echo Starting Restaurant Inventory Prediction Project...
echo.

REM Check if we're in the correct directory
if not exist "Code" (
    echo Error: Code directory not found. Make sure you're in the project root directory.
    pause
    exit /b 1
)

echo Available models:
echo 1. LSTM Model
echo 2. Prophet Model
echo.

set /p choice="Enter your choice (1-2): "

if "%choice%"=="1" (
    echo Starting LSTM Model...
    cd /d "%~dp0Code\LSTM_model"
    jupyter notebook
) else if "%choice%"=="2" (
    echo Starting Prophet Model...
    cd /d "%~dp0Code\Prophet_model"
    jupyter notebook
) else (
    echo Invalid choice. Please run the script again.
)

pause