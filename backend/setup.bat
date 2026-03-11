@echo off
REM GenAI Interview Assistant - Windows Backend Setup Script

echo.
echo ========================================
echo GenAI Interview Assistant - Setup
echo ========================================
echo.

REM Check Python
python --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Python not found. Please install Python 3.9+
    pause
    exit /b 1
)

echo [1/5] Python found
echo.

REM Create virtual environment
echo [2/5] Creating virtual environment...
python -m venv venv
if errorlevel 1 (
    echo ERROR: Failed to create virtual environment
    pause
    exit /b 1
)

REM Activate virtual environment
echo [3/5] Activating virtual environment...
call venv\Scripts\activate.bat
if errorlevel 1 (
    echo ERROR: Failed to activate virtual environment
    pause
    exit /b 1
)

REM Upgrade pip
echo [4/5] Upgrading pip...
python -m pip install --upgrade pip
if errorlevel 1 (
    echo WARNING: Failed to upgrade pip, continuing anyway...
)

REM Install dependencies
echo [5/5] Installing dependencies...
echo.
echo Attempting to install requirements.txt...
pip install -r requirements.txt

if errorlevel 1 (
    echo.
    echo WARNING: Failed to install requirements.txt
    echo.
    echo Trying alternative installation method...
    echo Installing requirements-simple.txt...
    pip install -r requirements-simple.txt
    
    if errorlevel 1 (
        echo.
        echo ERROR: Failed to install dependencies
        echo Please see WINDOWS_INSTALLATION_FIX.md for solutions
        pause
        exit /b 1
    )
    
    echo.
    echo Installing sentence-transformers separately...
    pip install sentence-transformers --no-build-isolation
    
    if errorlevel 1 (
        echo.
        echo WARNING: sentence-transformers installation failed
        echo See WINDOWS_INSTALLATION_FIX.md for alternative solutions
    )
)

echo.
echo ========================================
echo Setup Complete!
echo ========================================
echo.
echo Virtual environment is activated.
echo.
echo To run the backend:
echo   python main.py
echo.
echo Backend will run at: http://localhost:8000
echo API Docs at: http://localhost:8000/docs
echo.
pause
