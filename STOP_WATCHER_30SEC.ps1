$ErrorActionPreference = "Continue"

$Root = Split-Path -Parent $MyInvocation.MyCommand.Path
$PidPath = Join-Path $Root "runtime\github_watch.pid"

if (-not (Test-Path $PidPath)) {
    Write-Host "No watcher PID file found."
    exit 0
}

$WatcherPid = Get-Content -LiteralPath $PidPath -Raw
$WatcherPid = $WatcherPid.Trim()
if (-not $WatcherPid) {
    Write-Host "Watcher PID file is empty."
    exit 0
}

Stop-Process -Id ([int]$WatcherPid) -Force -ErrorAction SilentlyContinue
Remove-Item -LiteralPath $PidPath -Force -ErrorAction SilentlyContinue
Write-Host "Watcher stopped: PID $WatcherPid"
