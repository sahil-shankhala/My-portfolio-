@echo off
title Sports Complex Frontend (Web & Mobile Portal)
cd /d "%~dp0frontend"
echo ========================================================
echo   SPORTS COMPLEX MANAGEMENT SYSTEM - FRONTEND APP
echo   Centralized Athletic Operations
echo ========================================================
echo.
echo [*] Starting Frontend Server on all network interfaces...
set "LAN_IP=127.0.0.1"
for /f "tokens=*" %%i in ('python -c "import socket; print(socket.gethostbyname(socket.gethostname()))" 2^>nul') do set "LAN_IP=%%i"
echo [OK] Local PC Access:   http://localhost:5173/
echo [OK] Mobile Access:     http://%LAN_IP%:5173/
echo.
start "" http://localhost:5173/
npm run dev -- --host 0.0.0.0 --port 5173
pause
