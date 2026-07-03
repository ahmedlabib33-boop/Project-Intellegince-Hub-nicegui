$ErrorActionPreference = "Stop"

$Root = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $Root

if (-not (Test-Path ".\.venv\Scripts\python.exe")) {
    & (Join-Path $Root "SETUP_NICEGUI_ENV.ps1")
}

$env:NICEGUI_HOST = if ($env:NICEGUI_HOST) { $env:NICEGUI_HOST } else { "127.0.0.1" }
$env:NICEGUI_PORT = if ($env:NICEGUI_PORT) { $env:NICEGUI_PORT } else { "18765" }

Write-Host "Starting SAMCO NiceGUI Command Center"
Write-Host "Local URL: http://$($env:NICEGUI_HOST):$($env:NICEGUI_PORT)"
Write-Host ""

& ".\.venv\Scripts\python.exe" -m nicegui_app.main
