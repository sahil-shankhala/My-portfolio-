@echo off
title Sports Complex Management System - Stop Docker
color 0c

echo ======================================================================
echo    Stopping Sports Complex Management System Containers...
echo ======================================================================
echo.

docker compose down

echo.
echo [✓] All containers stopped safely and cleaned up.
pause
