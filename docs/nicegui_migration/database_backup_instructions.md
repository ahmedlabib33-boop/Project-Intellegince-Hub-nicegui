# Database Backup Instructions

Before database migration or destructive maintenance:

```powershell
$stamp = Get-Date -Format 'yyyyMMdd_HHmmss'
New-Item -ItemType Directory -Force -Path "storage\db_backups\$stamp"
Copy-Item construction_system.db "storage\db_backups\$stamp\construction_system.db"
Copy-Item runtime\project_intelligence_hub_mobile_auth.sqlite "storage\db_backups\$stamp\project_intelligence_hub_mobile_auth.sqlite"
Copy-Item storage\problem_solving_history.sqlite "storage\db_backups\$stamp\problem_solving_history.sqlite"
```

The NiceGUI import workflow also creates CSV backups under `storage/nicegui_import_backups` before approved saves.

