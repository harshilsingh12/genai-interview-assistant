@echo off
REM GitHub Setup Script for GenAI Interview Assistant
REM This script automates the GitHub upload process

echo.
echo ========================================
echo GitHub Setup Script
echo ========================================
echo.

REM Check if git is installed
git --version >nul 2>&1
if errorlevel 1 (
    echo ERROR: Git is not installed!
    echo Please install Git from https://git-scm.com/download/win
    pause
    exit /b 1
)

echo [1/5] Initializing Git repository...
git init
if errorlevel 1 (
    echo ERROR: Failed to initialize git
    pause
    exit /b 1
)
echo OK: Git repository initialized

echo.
echo [2/5] Adding all files...
git add .
if errorlevel 1 (
    echo ERROR: Failed to add files
    pause
    exit /b 1
)
echo OK: Files added

echo.
echo [3/5] Checking git status...
git status
echo.

echo [4/5] Creating initial commit...
git commit -m "Initial commit: GenAI Interview Assistant with Groq LLM integration"
if errorlevel 1 (
    echo ERROR: Failed to create commit
    pause
    exit /b 1
)
echo OK: Initial commit created

echo.
echo ========================================
echo Next Steps:
echo ========================================
echo.
echo 1. Go to https://github.com/new
echo 2. Create a new repository named: genai-interview-assistant
echo 3. Copy the repository URL (https://github.com/YOUR_USERNAME/genai-interview-assistant.git)
echo 4. Run this command:
echo.
echo    git remote add origin https://github.com/YOUR_USERNAME/genai-interview-assistant.git
echo.
echo 5. Then push to GitHub:
echo.
echo    git push -u origin main
echo.
echo ========================================
echo.
pause
