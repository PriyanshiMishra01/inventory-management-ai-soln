@echo off
echo ============================================================
echo   RESTAURANT INVENTORY PREDICTION PROJECT
echo   Simple 2-Day Project Version
echo ============================================================
echo.

REM Check if we're in the correct directory
if not exist "Code" (
    echo Error: Code directory not found.
    echo Please run this script from the project root directory.
    pause
    exit /b 1
)

echo Select which model to run:
echo.
echo 1. LSTM Model (Deep Learning)
echo 2. Prophet Model (Time Series Forecasting)
echo 3. Run Both Models
echo.

set /p choice="Enter your choice (1-3): "

if "%choice%"=="1" (
    echo.
    echo ============================================================
    echo Running LSTM Model...
    echo ============================================================
    cd Code
    python simple_lstm.py
    cd ..
    echo.
    echo ============================================================
    echo LSTM Model Complete!
    echo Check Results folder for output graphs.
    echo ============================================================
) else if "%choice%"=="2" (
    echo.
    echo ============================================================
    echo Running Prophet Model...
    echo ============================================================
    cd Code
    python simple_prophet.py
    cd ..
    echo.
    echo ============================================================
    echo Prophet Model Complete!
    echo Check Results folder for output graphs.
    echo ============================================================
) else if "%choice%"=="3" (
    echo.
    echo ============================================================
    echo Running LSTM Model...
    echo ============================================================
    cd Code
    python simple_lstm.py
    echo.
    echo ============================================================
    echo Running Prophet Model...
    echo ============================================================
    python simple_prophet.py
    cd ..
    echo.
    echo ============================================================
    echo Both Models Complete!
    echo Check Results folder for output graphs.
    echo ============================================================
) else (
    echo Invalid choice. Please run the script again.
)

echo.
pause
