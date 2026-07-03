#Requires -Version 5.1

<#
REUSABLE GITHUB REPOSITORY UPDATER
----------------------------------
EDIT ONLY THE TWO VALUES BELOW.

Safety design:
- The local source folder is READ ONLY.
- No Git command is executed inside the local source folder.
- The GitHub repository is cloned into a temporary Windows folder.
- Files are copied FROM the local source folder TO the temporary clone.
- Files that exist only in GitHub are preserved.
- Git is uninstalled after the operation finishes, including if an error occurs.
#>

# ============================================================
# EDIT ONLY THESE TWO VALUES
# ============================================================

$SourceFolder = "D:\New SAMCO Dashboard\Samco-Mobile Dashboard"
$RepoUrl = "https://github.com/ahmedlabib33-boop/Project-Intellegince-Hub-nicegui"

# ============================================================
# DO NOT EDIT BELOW THIS LINE
# ============================================================

$ErrorActionPreference = "Stop"
$ProgressPreference    = "SilentlyContinue"

$GitUserName  = "Ahmed Labib"
$GitUserEmail = "ahmedlabib33@gmail.com"
$CommitMessage = "Repository update - $(Get-Date -Format 'yyyy-MM-dd HH:mm:ss')"

$TempRoot = Join-Path $env:TEMP (
    "github_safe_update_" + [Guid]::NewGuid().ToString("N")
)
$TempRepo = Join-Path $TempRoot "repository"

function Get-GitExecutable {
    $GitCommand = Get-Command git.exe -ErrorAction SilentlyContinue

    if ($GitCommand) {
        return $GitCommand.Source
    }

    $Candidates = @(
        "$env:ProgramFiles\Git\cmd\git.exe",
        "${env:ProgramFiles(x86)}\Git\cmd\git.exe",
        "$env:LOCALAPPDATA\Programs\Git\cmd\git.exe"
    )

    foreach ($Candidate in $Candidates) {
        if ($Candidate -and (Test-Path -LiteralPath $Candidate)) {
            return $Candidate
        }
    }

    return $null
}

function Invoke-Git {
    param(
        [Parameter(Mandatory = $true)]
        [string[]]$Arguments
    )

    & $script:GitExe @Arguments

    if ($LASTEXITCODE -ne 0) {
        throw "Git command failed: git $($Arguments -join ' ')"
    }
}

function Normalize-RepositoryUrl {
    param(
        [Parameter(Mandatory = $true)]
        [string]$Url
    )

    $CleanUrl = $Url.Trim().TrimEnd("/")

    if (-not $CleanUrl.EndsWith(".git", [System.StringComparison]::OrdinalIgnoreCase)) {
        $CleanUrl += ".git"
    }

    return $CleanUrl
}

$RepoUrl = Normalize-RepositoryUrl -Url $RepoUrl

Write-Host ""
Write-Host "============================================================" -ForegroundColor Cyan
Write-Host " SAFE LOCAL-FOLDER TO GITHUB UPDATER" -ForegroundColor Cyan
Write-Host "============================================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "READ-ONLY source folder:" -ForegroundColor Yellow
Write-Host $SourceFolder
Write-Host ""
Write-Host "Destination repository:" -ForegroundColor Yellow
Write-Host $RepoUrl
Write-Host ""

try {
    # --------------------------------------------------------
    # Validate inputs
    # --------------------------------------------------------

    if (-not (Test-Path -LiteralPath $SourceFolder -PathType Container)) {
        throw "The local source folder does not exist: $SourceFolder"
    }

    $SourceFolder = (Resolve-Path -LiteralPath $SourceFolder).Path
# --------------------------------------------------------
    # Ensure Git is installed
    # --------------------------------------------------------

    Write-Host "Checking Git..." -ForegroundColor Cyan
    $script:GitExe = Get-GitExecutable

    if (-not $script:GitExe) { throw "Git is required for repository update. Install Git or run the original safe updater as Administrator." }
    else {
        Write-Host "Git is already installed." -ForegroundColor Green
    }

    if (-not $script:GitExe) {
        throw "Git was installed, but git.exe could not be located."
    }

    Write-Host "Git executable: $script:GitExe" -ForegroundColor DarkGray

    # --------------------------------------------------------
    # Clone the existing repository into a temporary folder
    # --------------------------------------------------------

    New-Item -ItemType Directory -Path $TempRoot -Force | Out-Null

    Write-Host ""
    Write-Host "Cloning the GitHub repository into a temporary folder..." `
        -ForegroundColor Cyan

    Invoke-Git -Arguments @(
        "clone",
        "--single-branch",
        $RepoUrl,
        $TempRepo
    )

    # --------------------------------------------------------
    # Copy from the local folder into the temporary clone
    # --------------------------------------------------------

    Write-Host ""
    Write-Host "Copying files from the local folder..." -ForegroundColor Cyan
    Write-Host "The local folder is used only as a copy source." `
        -ForegroundColor Yellow

    & robocopy.exe `
        $SourceFolder `
        $TempRepo `
        /E `
        /COPY:DAT `
        /DCOPY:DAT `
        /R:2 `
        /W:2 `
        /XJ `
        /XD ".git" ".venv" "__pycache__" ".pytest_cache" ".tmp" ".nicegui" ".gradle" "node_modules" "dist" "build" "storage\nicegui_uploads" "tools\mingit" "mingit" "android_signing" `
        /XF ".git" ".env" ".env.local" "*.pyc" "*.pyo" "*.log" "*.zip" "*.jks" "*.keystore" "*.pem" "*.key" "key.properties" "local.properties"

    $RobocopyExitCode = $LASTEXITCODE

    # Robocopy exit codes 0 through 7 are successful/non-fatal.
    if ($RobocopyExitCode -gt 7) {
        throw "File copying failed. Robocopy exit code: $RobocopyExitCode"
    }

    # --------------------------------------------------------
    # Configure Git only inside the temporary repository
    # --------------------------------------------------------

    Invoke-Git -Arguments @(
        "-C", $TempRepo,
        "config", "user.name", $GitUserName
    )

    Invoke-Git -Arguments @(
        "-C", $TempRepo,
        "config", "user.email", $GitUserEmail
    )

    $Branch = (
        & $script:GitExe -C $TempRepo branch --show-current
    ).Trim()

    if ([string]::IsNullOrWhiteSpace($Branch)) {
        $Branch = "main"

        Invoke-Git -Arguments @(
            "-C", $TempRepo,
            "checkout", "-b", $Branch
        )
    }

    Write-Host ""
    Write-Host "Repository branch: $Branch" -ForegroundColor DarkGray

    # --------------------------------------------------------
    # Stage and detect changes
    # --------------------------------------------------------

    Invoke-Git -Arguments @(
        "-C", $TempRepo,
        "add", "--all"
    )

    & $script:GitExe -C $TempRepo diff --cached --quiet
    $DiffExitCode = $LASTEXITCODE

    if ($DiffExitCode -eq 0) {
        Write-Host ""
        Write-Host "No file changes were found." -ForegroundColor Yellow
        Write-Host "The GitHub repository is already up to date." `
            -ForegroundColor Green
    }
    elseif ($DiffExitCode -eq 1) {
        Write-Host ""
        Write-Host "Files prepared for upload:" -ForegroundColor Cyan
        & $script:GitExe -C $TempRepo status --short

        # ----------------------------------------------------
        # Commit and push
        # ----------------------------------------------------

        Invoke-Git -Arguments @(
            "-C", $TempRepo,
            "commit",
            "-m", $CommitMessage
        )

        Write-Host ""
        Write-Host "Uploading the update to GitHub..." -ForegroundColor Cyan
        Write-Host "Complete the GitHub browser sign-in if requested." `
            -ForegroundColor Yellow

        Invoke-Git -Arguments @(
            "-C", $TempRepo,
            "push",
            "--set-upstream",
            "origin",
            $Branch
        )

        Write-Host ""
        Write-Host "SUCCESS: The repository was updated." `
            -ForegroundColor Green
    }
    else {
        throw "Git could not check the staged changes. Exit code: $DiffExitCode"
    }
}
catch {
    Write-Host ""
    Write-Host "PROCESS FAILED:" -ForegroundColor Red
    Write-Host $_.Exception.Message -ForegroundColor Red
    Write-Host ""
    Write-Host "The original local source folder was not modified by this script." `
        -ForegroundColor Yellow
}
finally {
    # --------------------------------------------------------
    # Delete only the temporary working folder
    # --------------------------------------------------------

    if (Test-Path -LiteralPath $TempRoot) {
        Write-Host ""
        Write-Host "Deleting the temporary repository copy..." `
            -ForegroundColor Cyan

        Remove-Item `
            -LiteralPath $TempRoot `
            -Recurse `
            -Force `
            -ErrorAction SilentlyContinue
    }
    Write-Host "Skipping Git uninstall in non-admin automation wrapper." -ForegroundColor Yellow
Write-Host "============================================================" -ForegroundColor Cyan
    Write-Host " FINISHED" -ForegroundColor Cyan
    Write-Host "============================================================" -ForegroundColor Cyan
    Write-Host ""
    Write-Host "Your local folder remains the source only:" `
        -ForegroundColor Green
    Write-Host $SourceFolder -ForegroundColor Green
    Write-Host ""
}

Write-Host "Configured updater finished."

