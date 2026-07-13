@echo off
title AI Banking Platform

echo ==========================================
echo Starting AI Banking Platform...
echo ==========================================

echo.
echo Starting Backend...

start "Backend" cmd /k "cd /d %~dp0 && call venv\Scripts\activate && cd backend && uvicorn app.main:app --reload"

timeout /t 3 >nul

echo.
echo Starting Frontend...

start "Frontend" cmd /k "cd /d %~dp0frontend && npm run dev"

echo.
echo ==========================================
echo Backend  : http://127.0.0.1:8000/docs
echo Frontend : http://localhost:5173
echo ==========================================

pause