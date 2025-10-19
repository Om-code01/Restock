@echo off
cls
echo ========================================
echo   ADMIN PANEL LAUNCHER
echo ========================================
echo.
echo [Step 1] Checking if server is running...
netstat -ano | findstr :5000 >nul
if %errorlevel% equ 0 (
    echo Server is RUNNING - Good!
) else (
    echo Server is NOT running - Starting it now...
    start "Finance Server" cmd /k "python app.py"
    echo Waiting 4 seconds for server to start...
    timeout /t 4 /nobreak >nul
)
echo.
echo [Step 2] Opening Admin Panel...
start "" "admin.html"
echo.
echo ========================================
echo   ADMIN PANEL OPENED!
echo ========================================
echo.
echo If you see errors in admin panel:
echo 1. Make sure the server window stays open
echo 2. Wait a few more seconds and refresh
echo.
pause
