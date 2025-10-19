@echo off
title Finance Web App Server
color 0A
cls
echo.
echo ========================================
echo    FINANCE WEB APP - RUNNING
echo ========================================
echo.
echo Server starting on http://localhost:5000
echo.
echo Opening browser in 3 seconds...
echo.

start /MIN python app.py
timeout /t 3 /nobreak >nul
start "" "http://localhost:5000" 2>nul
start "" "register.html"

echo ========================================
echo   SERVER IS NOW RUNNING!
echo ========================================
echo.
echo Your browser should open automatically.
echo.
echo KEEP THIS WINDOW OPEN!
echo.
echo Press any key to STOP the server...
pause >nul

echo.
echo Stopping server...
taskkill /F /IM python.exe /T >nul 2>&1
echo Server stopped.
timeout /t 2 >nul
