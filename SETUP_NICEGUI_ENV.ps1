$ErrorActionPreference = "Stop"

$Root = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $Root

function Find-Python {
    try {
        py -3 -c "import sys; print(sys.executable)" 2>$null
        if ($LASTEXITCODE -eq 0) { return @{ Command = "py"; Args = @("-3") } }
    } catch {
    }

    try {
        python -c "import sys; print(sys.executable)" 2>$null
        if ($LASTEXITCODE -eq 0) { return @{ Command = "python"; Args = @() } }
    } catch {
    }

    throw "Python 3 was not found. Install Python 3.11+ or add it to PATH."
}

if (-not (Test-Path ".\.venv\Scripts\python.exe")) {
    $python = Find-Python
    Write-Host "Creating virtual environment in $Root\.venv"
    & $python.Command @($python.Args) -m venv .venv
}

$VenvPython = Join-Path $Root ".venv\Scripts\python.exe"
& $VenvPython -m pip install --upgrade pip
& $VenvPython -m pip install -r requirements.txt

Write-Host ""
Write-Host "NiceGUI environment is ready:"
Write-Host "  $VenvPython"
