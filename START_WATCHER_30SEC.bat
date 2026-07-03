@echo off
setlocal
cd /d "%~dp0"
if not exist runtime mkdir runtime
powershell.exe -NoProfile -ExecutionPolicy Bypass -Command "Start-Process powershell.exe -WindowStyle Hidden -ArgumentList '-NoProfile -ExecutionPolicy Bypass -File ""%CD%\WATCH_AND_SYNC_REPO_30SEC.ps1""'"
echo GitHub sync watcher started.
echo Log: %CD%\runtime\github_watch.log
echo PID file: %CD%\runtime\github_watch.pid
