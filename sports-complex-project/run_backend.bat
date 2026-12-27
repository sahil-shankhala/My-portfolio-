@echo off
title Sports Complex Backend (Django REST Framework)
cd /d "%~dp0backend"
echo ========================================================
echo   SPORTS COMPLEX MANAGEMENT SYSTEM - BACKEND SERVER
echo   Centralized Athletic Operations
echo ========================================================
echo.
echo [*] Applying database migrations...
python manage.py migrate
echo.
echo [*] Checking database seed data...
python seed_data.py
echo.
set "LAN_IP=127.0.0.1"
for /f "tokens=*" %%i in ('python -c "import socket; print(socket.gethostbyname(socket.gethostname()))" 2^>nul') do set "LAN_IP=%%i"
echo [OK] Starting Django Development Server on all interfaces (0.0.0.0:8000)...
echo [OK] Local PC Access:   http://127.0.0.1:8000/
echo [OK] Mobile Access:     http://%LAN_IP%:8000/
echo.
python manage.py runserver 0.0.0.0:8000
pause
