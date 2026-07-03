$ErrorActionPreference = "Continue"

$Root = Split-Path -Parent $MyInvocation.MyCommand.Path
$UpdateScript = Join-Path $Root "UPDATE_GITHUB_REPO_SAFE.ps1"
$RuntimeDir = Join-Path $Root "runtime"
$LogPath = Join-Path $RuntimeDir "github_watch.log"
$PidPath = Join-Path $RuntimeDir "github_watch.pid"

New-Item -ItemType Directory -Force -Path $RuntimeDir | Out-Null
Set-Content -LiteralPath $PidPath -Value $PID -Encoding ASCII

function Write-WatchLog([string]$Message) {
    $line = "$(Get-Date -Format o) $Message"
    Add-Content -LiteralPath $LogPath -Value $line
    Write-Host $line
}

function Get-WorkspaceFingerprint {
    $excludedDirs = @('\.git\', '\.venv\', '\__pycache__\', '\.pytest_cache\', '\.tmp\', '\storage\nicegui_uploads\', '\tools\mingit\')
    $files = Get-ChildItem -LiteralPath $Root -Recurse -File -Force -ErrorAction SilentlyContinue |
        Where-Object {
            $full = $_.FullName
            if ($_.Name -like "*.log" -or $_.Name -like "*.zip" -or $_.Name -eq "github_watch.pid") { return $false }
            foreach ($dir in $excludedDirs) {
                if ($full -like "*$dir*") { return $false }
            }
            return $true
        } |
        Sort-Object FullName |
        ForEach-Object {
            "$($_.FullName)|$($_.Length)|$($_.LastWriteTimeUtc.Ticks)"
        }
    $joined = $files -join "`n"
    $bytes = [Text.Encoding]::UTF8.GetBytes($joined)
    $sha = [Security.Cryptography.SHA256]::Create()
    ([BitConverter]::ToString($sha.ComputeHash($bytes))).Replace("-", "")
}

Write-WatchLog "Watcher started for $Root"
$lastFingerprint = Get-WorkspaceFingerprint

while ($true) {
    Start-Sleep -Seconds 30
    $currentFingerprint = Get-WorkspaceFingerprint
    if ($currentFingerprint -ne $lastFingerprint) {
        Write-WatchLog "Change detected; running safe GitHub updater."
        try {
            $syncOutput = & powershell.exe -NoProfile -ExecutionPolicy Bypass -File $UpdateScript 2>&1
            foreach ($line in $syncOutput) {
                Add-Content -LiteralPath $LogPath -Value ([string]$line) -Encoding UTF8
            }
            if ($LASTEXITCODE -eq 0) {
                Write-WatchLog "Sync attempt completed successfully."
            } else {
                Write-WatchLog "Sync attempt failed with exit code $LASTEXITCODE."
            }
        } catch {
            Write-WatchLog "Sync attempt failed: $($_.Exception.Message)"
        }
        $lastFingerprint = Get-WorkspaceFingerprint
    }
}
