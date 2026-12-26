@echo off
title Sports Complex Mobile App (Expo / React Native)
cd /d "%~dp0mobile_app"
echo ========================================================
echo   SPORTS COMPLEX MANAGEMENT - REACT NATIVE EXPO APP
echo   Centralized Athletic Operations
echo ========================================================
echo.
if not exist "node_modules\" (
    echo [*] First time setup: Installing Expo modules...
    cmd.exe /c npm install
)
echo.
echo [*] Starting Expo Development Server...
echo [*] Open Expo Go app on your phone and scan the QR code!
echo.
npx expo start
pause
