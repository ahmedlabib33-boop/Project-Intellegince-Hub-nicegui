@echo off
setlocal EnableExtensions
cd /d "%~dp0"

set "PORT=%PIH_NICEGUI_PORT%"
if "%PORT%"=="" set "PORT=18765"
set "PY=%cd%\.venv\Scripts\python.exe"

if not exist "%PY%" (
  set "PY=python"
)

for /f "tokens=5" %%P in ('netstat -ano ^| findstr /r /c:":%PORT% .*LISTENING"') do (
  taskkill /PID %%P /F >nul 2>nul
)

echo Launching Project Intelligence Hub NiceGUI on http://127.0.0.1:%PORT%
start "PIH NiceGUI" /min "%PY%" -m nicegui_app.main
timeout /t 6 /nobreak >nul
powershell -NoProfile -Command "Start-Process 'http://127.0.0.1:%PORT%'"
exit /b 0

