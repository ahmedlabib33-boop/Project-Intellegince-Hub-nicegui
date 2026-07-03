$ErrorActionPreference = "Stop"

$Root = Split-Path -Parent $MyInvocation.MyCommand.Path
$SafeUpdater = "C:\Users\pc\Documents\PowerShell Scripts\Safe_Update_GitHub_Repo.ps1"
$ConfiguredDir = Join-Path $Root "tools"
$ConfiguredUpdater = Join-Path $ConfiguredDir "Safe_Update_GitHub_Repo.configured.ps1"
$RepoUrl = "https://github.com/ahmedlabib33-boop/Project-Intellegince-Hub-nicegui"
$LocalGitCmd = Join-Path $Root "tools\mingit\cmd"
$LocalGitBin = Join-Path $Root "tools\mingit\mingw64\bin"

if (-not (Test-Path $SafeUpdater)) {
    throw "Safe updater script was not found: $SafeUpdater"
}

New-Item -ItemType Directory -Force -Path $ConfiguredDir | Out-Null
if (Test-Path (Join-Path $LocalGitCmd "git.exe")) {
    $env:Path = "$LocalGitCmd;$LocalGitBin;$env:Path"
}
$content = Get-Content -LiteralPath $SafeUpdater -Raw
$content = $content -replace '\$SourceFolder\s*=\s*".*?"', ('$SourceFolder = "' + $Root + '"')
$content = $content -replace '\$RepoUrl\s*=\s*".*?"', ('$RepoUrl = "' + $RepoUrl + '"')
$content = $content -replace '(?m)^#Requires -RunAsAdministrator\r?\n', ''
$content = $content -replace '(?s)\s*if \(-not \(Get-Command winget\.exe -ErrorAction SilentlyContinue\)\) \{\s*throw "WinGet is not available\. Install or update Microsoft App Installer first\."\s*\}\s*', "`r`n"
$content = $content -replace '(?s)if \(-not \$script:GitExe\) \{\s*Write-Host "Downloading and installing Git\.\.\." -ForegroundColor Cyan.*?Start-Sleep -Seconds 2\s*\$script:GitExe = Get-GitExecutable\s*\}', 'if (-not $script:GitExe) { throw "Git is required for repository update. Install Git or run the original safe updater as Administrator." }'
$content = $content -replace '(?s)\s*# --------------------------------------------------------\s*# Always uninstall Git as requested\s*# --------------------------------------------------------\s*Write-Host ""\s*Write-Host "Uninstalling Git\.\.\." -ForegroundColor Cyan.*?Write-Host ""\s*', ("`r`n" + '    Write-Host "Skipping Git uninstall in non-admin automation wrapper." -ForegroundColor Yellow' + "`r`n")
$content = $content -replace '/XD "\.git" `\r?\n\s*/XF "\.git"', @'
/XD ".git" ".venv" "__pycache__" ".pytest_cache" ".tmp" ".nicegui" ".gradle" "node_modules" "dist" "build" "storage\nicegui_uploads" "tools\mingit" "mingit" "android_signing" `
        /XF ".git" ".env" ".env.local" "*.pyc" "*.pyo" "*.log" "*.zip" "*.jks" "*.keystore" "*.pem" "*.key" "key.properties" "local.properties"
'@
$content = $content -replace 'Read-Host\s+"Press Enter to close"', 'Write-Host "Configured updater finished."'
Set-Content -LiteralPath $ConfiguredUpdater -Value $content -Encoding UTF8

Write-Host "Running configured safe GitHub updater"
Write-Host "  Source: $Root"
Write-Host "  Repo:   $RepoUrl"
Write-Host "  Script: $ConfiguredUpdater"

$previousErrorActionPreference = $ErrorActionPreference
$ErrorActionPreference = "Continue"
$updateOutput = & powershell.exe -NoProfile -ExecutionPolicy Bypass -File $ConfiguredUpdater 2>&1
$childExitCode = $LASTEXITCODE
$ErrorActionPreference = $previousErrorActionPreference
$updateOutput | ForEach-Object { Write-Host $_ }
if ($childExitCode -ne 0 -or (($updateOutput -join "`n") -match "PROCESS FAILED")) {
    Write-Error "Configured safe updater failed with exit code $childExitCode."
    exit 1
}

exit 0
