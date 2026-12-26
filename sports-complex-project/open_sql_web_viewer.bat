@echo off
title Sports Complex SQL Database Visualizer
color 0b
echo ======================================================================
echo    SPORTS COMPLEX MANAGEMENT SYSTEM - SQL WEB VIEWER (GUI)
echo ======================================================================
echo Starting interactive database visualizer on http://localhost:8080 ...
echo.
start http://localhost:8080
python sql_web_viewer.py
pause
