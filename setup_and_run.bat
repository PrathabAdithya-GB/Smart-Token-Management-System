@echo off
title SmartQ - Smart Token System
color 0A

echo.
echo  ==========================================
echo     SmartQ - Smart Token System
echo     Windows Setup and Launch
echo  ==========================================
echo.

python --version >nul 2>&1
IF ERRORLEVEL 1 (
    echo  ERROR: Python not found.
    echo  Install from https://www.python.org/downloads/
    echo  Check "Add Python to PATH" during install!
    pause
    exit /b 1
)
echo  OK: Python found -
python --version
echo.

echo  Step 1/4: Installing Django...
python -m pip install django --quiet --no-warn-script-location
IF ERRORLEVEL 1 (
    echo  ERROR: Could not install Django. Check internet connection.
    pause
    exit /b 1
)
echo  OK: Django ready.
echo.

echo  Step 2/4: Setting up database...
python manage.py makemigrations token_app --no-input
python manage.py migrate --no-input
echo  OK: Database ready.
echo.

echo  Step 3/4: Creating demo accounts...
python create_accounts.py
echo  OK: Accounts ready.
echo.

echo  ==========================================
echo   READY!
echo.
echo   Open:   http://127.0.0.1:8000
echo.
echo   User  : user@smartq.com  /  user123
echo   Admin : admin@smartq.com /  admin123
echo.
echo   Admin Panel: http://127.0.0.1:8000/admin-dashboard/
echo  ==========================================
echo.
echo  Step 4/4: Starting server (press Ctrl+C to stop)
echo.

python manage.py runserver

pause
