@echo off
title Sports Complex Management System - Docker Launcher
color 0b

echo ======================================================================
echo    SPORTS COMPLEX MANAGEMENT SYSTEM - DOCKER RUNNER
echo ======================================================================
echo.

echo [*] Checking Docker daemon status...
docker info >nul 2>&1
if %errorlevel% neq 0 (
    echo [ERROR] Docker is not running!
    echo Please start Docker Desktop and run this script again.
    pause
    exit /b 1
)

echo [1/3] Building and starting Docker containers (Backend + Frontend)...
docker compose up --build -d

if %errorlevel% neq 0 (
    echo [ERROR] Docker compose failed to start.
    pause
    exit /b %errorlevel%
)

echo.
echo [2/3] Waiting for containers to become healthy...
timeout /t 4 /nobreak >nul

echo.
echo ======================================================================
echo   [SUCCESS] System is live and portable in Docker containers!
echo ======================================================================
echo.
echo   Frontend (Web App)     : http://localhost:5173
echo   Backend (REST API)     : http://localhost:8000/api/
echo   Django Administration  : http://localhost:8000/admin/
echo   SQL Database Visualizer: http://localhost:8080
echo.
echo   To stop all containers anytime, run: docker_stop.bat
echo ======================================================================
echo.

start http://localhost:5173
start http://localhost:8080
pause
