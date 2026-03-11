@echo off
REM GenAI Interview Assistant - Windows Frontend Setup Script

echo.
echo ========================================
echo GenAI Interview Assistant - Frontend Setup
echo ========================================
echo.

REM Check Node.js
node --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Node.js not found. Please install Node.js 16+
    echo Download from: https://nodejs.org/
    pause
    exit /b 1
)

echo [1/3] Node.js found: 
node --version

REM Check npm
npm --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: npm not found
    pause
    exit /b 1
)

echo [2/3] npm found: 
npm --version
echo.

REM Install dependencies
echo [3/3] Installing dependencies...
call npm install

if errorlevel 1 (
    echo ERROR: Failed to install dependencies
    pause
    exit /b 1
)

echo.
echo ========================================
echo Setup Complete!
echo ========================================
echo.
echo To run the frontend:
echo   npm run dev
echo.
echo Frontend will run at: http://localhost:3000
echo.
pause
