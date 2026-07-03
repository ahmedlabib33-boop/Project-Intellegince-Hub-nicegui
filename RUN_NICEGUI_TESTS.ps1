param(
    [string]$Python = ""
)

$ErrorActionPreference = "Stop"
Set-Location -LiteralPath $PSScriptRoot

if (-not $Python) {
    $venvPython = Join-Path $PSScriptRoot ".venv\Scripts\python.exe"
    if (Test-Path -LiteralPath $venvPython) {
        $Python = $venvPython
    } else {
        $Python = "python"
    }
}

Write-Host "Using Python: $Python"
& $Python -m compileall -q nicegui_app src services reports modules contract_claims_center.py auth.py
New-Item -ItemType Directory -Force -Path ".tmp\pytest-nicegui" | Out-Null
& $Python -m pytest tests tests/nicegui --basetemp ".tmp\pytest-nicegui"
