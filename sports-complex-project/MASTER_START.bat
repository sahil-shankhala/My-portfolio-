@echo off
setlocal enabledelayedexpansion
title Sports Complex Management System - Master Auto Setup & Runner
color 0b

:: Navigate to the directory of this batch file
cd /d "%~dp0"

echo ======================================================================
echo   SPORTS COMPLEX MANAGEMENT SYSTEM
echo   Master 1-Click Setup, Dependency Installer & System Runner
echo ======================================================================
echo.

:: ----------------------------------------------------------------------
:: STEP 0: Dynamically Detect LAN IP Address
:: ----------------------------------------------------------------------
set "LAN_IP=127.0.0.1"
for /f "tokens=*" %%i in ('python -c "import socket; print(socket.gethostbyname(socket.gethostname()))" 2^>nul') do (
    set "LAN_IP=%%i"
)

:: ----------------------------------------------------------------------
:: STEP 1: Check for Docker Environment
:: ----------------------------------------------------------------------
set "DOCKER_ACTIVE=0"
docker info >nul 2>&1
if %errorlevel% equ 0 (
    set "DOCKER_ACTIVE=1"
    echo [DETECTED] Docker is installed and running on this system!
    echo.
    echo   [1] Start via Docker Containers (Frontend + Backend + SQL Viewer)
    echo   [2] Start natively via Local Python & Node.js
    echo.
    choice /c 12 /t 5 /d 1 /m "Select Mode [Auto-choosing Option 1 in 5 seconds]: "
    if !errorlevel! equ 1 (
        goto RUN_DOCKER
    )
)

:: ----------------------------------------------------------------------
:: NATIVE MODE: Setup & Run with Local Python & Node.js
:: ----------------------------------------------------------------------
:RUN_NATIVE
echo.
echo ======================================================================
echo   PHASE 1: CHECKING & CONFIGURING PYTHON ENVIRONMENT
echo ======================================================================

:: 1. Check Python
where python >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Python is not installed or not added to system PATH!
    echo.
    echo Please install Python 3.10+ from: https://www.python.org/downloads/
    echo NOTE: Make sure to check "Add Python to PATH" during installation.
    echo.
    pause
    exit /b 1
)

for /f "tokens=*" %%v in ('python --version 2^>^&1') do echo [OK] Found Python: %%v

:: 2. Check and Install Python Dependencies
echo [*] Checking Python packages (Django, DRF, JWT, CORS)...
python -c "import django, rest_framework, rest_framework_simplejwt, corsheaders" >nul 2>&1
if %errorlevel% neq 0 (
    echo [*] Required Python packages not found. Auto-installing...
    echo [*] Running: pip install -r backend\requirements.txt
    python -m pip install -r backend\requirements.txt
    if !errorlevel! neq 0 (
        echo [ERROR] Failed to install Python dependencies. Check internet connection.
        pause
        exit /b 1
    )
    echo [OK] Python dependencies installed successfully!
) else (
    echo [OK] All core Python packages are already installed.
)

:: 3. Database Migrations & Initial Data
echo.
echo [*] Applying database schema migrations...
python backend\manage.py migrate --noinput

echo [*] Checking database initial seed data...
python -c "import os, django; os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'sports_backend.settings'); django.setup(); from django.contrib.auth.models import User; exit(0 if User.objects.count() > 0 else 1)" >nul 2>&1
if %errorlevel% neq 0 (
    echo [*] Database is empty. Seeding initial records, teams, and matches...
    python backend\seed_data.py
    echo [OK] Initial seed data created successfully!
) else (
    echo [OK] Database contains active records.
)

:: ----------------------------------------------------------------------
echo.
echo ======================================================================
echo   PHASE 2: CHECKING & CONFIGURING FRONTEND ENVIRONMENT
echo ======================================================================

where node >nul 2>&1
if %errorlevel% neq 0 (
    echo [WARNING] Node.js is not found on this machine!
    echo Checking if pre-built production bundle exists...
    if exist "frontend\dist\index.html" (
        echo [OK] Pre-built production bundle found in frontend\dist!
        echo The application will run using production assets.
        goto START_SERVERS
    ) else (
        echo [ERROR] Node.js is required for initial build.
        echo Please install Node.js from: https://nodejs.org/
        pause
        exit /b 1
    )
)

for /f "tokens=*" %%v in ('node --version 2^>^&1') do echo [OK] Found Node.js: %%v

:: Check frontend node_modules
if not exist "frontend\node_modules\" (
    echo [*] Frontend dependencies missing. Auto-installing npm packages...
    pushd frontend
    call npm install
    popd
    echo [OK] Frontend packages installed successfully!
) else (
    echo [OK] Frontend node_modules directory exists.
)

:: ----------------------------------------------------------------------
:START_SERVERS
echo.
echo ======================================================================
echo   PHASE 3: LAUNCHING ALL SPORTS COMPLEX SERVICES
echo ======================================================================

:: Launch 1: Django Backend Server
echo [*] [1/3] Launching Django REST API Server (Port 8000)...
start "Sports Complex - Backend API (Django)" cmd.exe /c "cd /d \"%~dp0backend\" && python manage.py runserver 0.0.0.0:8000"

:: Launch 2: SQL Database Visualizer
echo [*] [2/3] Launching SQL Database Visualizer (Port 8080)...
start "Sports Complex - SQL Web Studio" cmd.exe /c "cd /d \"%~dp0\" && python sql_web_viewer.py"

:: Launch 3: React Frontend Web Portal
echo [*] [3/3] Launching React 19 Frontend Portal (Port 5173)...
start "Sports Complex - Frontend Portal (React 19)" cmd.exe /c "cd /d \"%~dp0frontend\" && npm run dev -- --host 0.0.0.0 --port 5173"

:: Wait for servers to spin up
echo [*] Waiting 4 seconds for servers to initialize...
timeout /t 4 /nobreak >nul

goto SUCCESS_BANNER

:: ----------------------------------------------------------------------
:: DOCKER MODE: Build and Run via Docker Compose
:: ----------------------------------------------------------------------
:RUN_DOCKER
echo.
echo ======================================================================
echo   STARTING SYSTEM IN DOCKER CONTAINERS
echo ======================================================================
echo [*] Building and launching containers (Frontend + Backend + SQL Viewer)...
docker compose up --build -d

if %errorlevel% neq 0 (
    echo [ERROR] Docker compose failed to start.
    echo Falling back to Native Mode...
    goto RUN_NATIVE
)

echo [*] Waiting 4 seconds for container healthchecks...
timeout /t 4 /nobreak >nul

:: ----------------------------------------------------------------------
:SUCCESS_BANNER
echo.
echo ======================================================================
echo   [SUCCESS] ALL SPORTS COMPLEX SERVICES ARE LIVE!
echo ======================================================================
echo.
echo   [1] Frontend Web Portal    : http://localhost:5173/
echo   [2] Mobile / LAN Access     : http://!LAN_IP!:5173/
echo   [3] Backend REST API        : http://localhost:8000/api/
echo   [4] Django Admin Portal     : http://localhost:8000/admin/
echo   [5] SQL Database Visualizer : http://localhost:8080/
echo.
echo   Press any key to open the Web Portal & SQL Visualizer in browser...
echo ======================================================================
pause >nul

start http://localhost:5173/
start http://localhost:8080/

echo.
echo System is actively running. Keep the server terminal windows open.
echo To shut down all services, simply close the respective command windows.
pause
exit /b 0
