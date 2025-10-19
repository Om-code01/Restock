@echo off
echo Restarting server with new features...
taskkill /F /IM python.exe >nul 2>&1
timeout /t 1 /nobreak >nul
start "Finance Server" cmd /k "python app.py"
timeout /t 4 /nobreak >nul
echo Opening Admin Panel...
start "" "admin.html"
echo Done!
pause
