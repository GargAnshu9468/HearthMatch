@echo off
setlocal EnableDelayedExpansion

echo 💕 HeartMatch Dating Platform Setup
echo ====================================
echo.

:: Check Python
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python is not installed or not in PATH
    echo Please install Python 3 and try again.
    pause
    exit /b
)

:: Initialize git if not already
if not exist ".git" (
    echo Initializing git repository...
    git init
    git remote add origin https://github.com/GargAnshu9468/HearthMatch.git
    echo Git initialized and remote added.
)

:: Pull latest changes
echo Checking for updates...
git pull origin main

:: Create virtual environment if not exists
if not exist "venv\Scripts\activate.bat" (
    echo Creating virtual environment...
    python -m venv venv
    echo Virtual environment created.
)

:: Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate.bat

:: Upgrade pip
echo Upgrading pip...
python -m pip install --upgrade pip >nul 2>&1

:: Install dependencies
echo Installing dependencies...
python -m pip install -r requirements.txt >nul 2>&1

:: Run migrations
echo Running migrations...
python manage.py makemigrations >nul 2>&1
python manage.py migrate >nul 2>&1

:: Collect static files
echo Collecting static files...
python manage.py collectstatic --noinput >nul 2>&1

:: Create superuser if not exists
echo Initializing admin user...
python manage.py initadmin

echo.
echo 🎯 Setup complete!
echo Happy Matching 💕
echo.

:: Start server
echo Starting server...
start "" python manage.py runserver 127.0.0.1:8000

:: Wait briefly
timeout /t 5 /nobreak >nul

:: Open browser
start "" http://127.0.0.1:8000

endlocal
