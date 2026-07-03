# SAMCO Mobile Dashboard - NiceGUI Run Prompts

Use these commands from PowerShell or the VS Code integrated terminal.

## Open The Project In VS Code

```powershell
cd "D:\New SAMCO Dashboard\Samco-Mobile Dashboard"
code .
```

## Create Or Refresh The Python Environment

```powershell
cd "D:\New SAMCO Dashboard\Samco-Mobile Dashboard"
powershell -ExecutionPolicy Bypass -File ".\SETUP_NICEGUI_ENV.ps1"
```

## Run The Full Test Suite

```powershell
cd "D:\New SAMCO Dashboard\Samco-Mobile Dashboard"
.\.venv\Scripts\python.exe -m compileall -q nicegui_app src services reports modules contract_claims_center.py auth.py
.\.venv\Scripts\python.exe -m pytest tests tests\nicegui --basetemp .tmp\pytest-nicegui
```

## Launch The NiceGUI Command Center

```powershell
cd "D:\New SAMCO Dashboard\Samco-Mobile Dashboard"
powershell -ExecutionPolicy Bypass -File ".\RUN_NICEGUI_APP.ps1"
```

Local URL:

```text
http://127.0.0.1:18765
```

Health check:

```powershell
Invoke-WebRequest -UseBasicParsing "http://127.0.0.1:18765/health"
```

## Update GitHub Once

This uses the approved safe updater script from:

```text
C:\Users\pc\Documents\PowerShell Scripts\Safe_Update_GitHub_Repo.ps1
```

Run:

```powershell
cd "D:\New SAMCO Dashboard\Samco-Mobile Dashboard"
powershell -ExecutionPolicy Bypass -File ".\UPDATE_GITHUB_REPO_SAFE.ps1"
```

Target repository:

```text
https://github.com/ahmedlabib33-boop/Project-Intellegince-Hub-nicegui
```

Current machine prerequisite:

```text
git.exe must be available on PATH, or the original safe updater must be run from an Administrator PowerShell window so it can install Git.
```

## Start 30-Second GitHub Watcher

```powershell
cd "D:\New SAMCO Dashboard\Samco-Mobile Dashboard"
.\START_WATCHER_30SEC.bat
```

Watcher log:

```text
D:\New SAMCO Dashboard\Samco-Mobile Dashboard\runtime\github_watch.log
```

## Stop 30-Second GitHub Watcher

```powershell
cd "D:\New SAMCO Dashboard\Samco-Mobile Dashboard"
powershell -ExecutionPolicy Bypass -File ".\STOP_WATCHER_30SEC.ps1"
```

## Original Streamlit Rollback Entry Points

The original Streamlit files remain in the folder for rollback/reference:

```powershell
cd "D:\New SAMCO Dashboard\Samco-Mobile Dashboard"
.\.venv\Scripts\streamlit.exe run app.py
.\.venv\Scripts\streamlit.exe run dashboard.py
.\.venv\Scripts\streamlit.exe run admin_app.py
```
