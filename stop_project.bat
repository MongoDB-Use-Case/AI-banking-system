@echo off
echo Stopping AI Banking Platform...

taskkill /F /IM python.exe >nul 2>&1
taskkill /F /IM node.exe >nul 2>&1

echo.
echo All services stopped.
pause