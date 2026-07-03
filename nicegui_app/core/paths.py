from __future__ import annotations

from pathlib import Path


APP_DIR = Path(__file__).resolve().parents[2]
NICEGUI_DIR = APP_DIR / "nicegui_app"
DOCS_DIR = APP_DIR / "docs" / "nicegui_migration"
PROJECTS_DIR = APP_DIR / "projects"
DATA_DIR = APP_DIR / "data"
RUNTIME_DIR = APP_DIR / "runtime"
STORAGE_DIR = APP_DIR / "storage"
REPORTS_DIR = APP_DIR / "reports"
OUTPUTS_DIR = APP_DIR / "11-outputs"
UPLOADS_DIR = STORAGE_DIR / "nicegui_uploads"
IMPORT_BACKUPS_DIR = STORAGE_DIR / "nicegui_import_backups"
AUDIT_LOG_PATH = STORAGE_DIR / "nicegui_audit.jsonl"

CONSTRUCTION_DB_PATH = APP_DIR / "construction_system.db"
AUTH_DB_PATH = RUNTIME_DIR / "project_intelligence_hub_mobile_auth.sqlite"
PROBLEM_SOLVING_HISTORY_DB_PATH = STORAGE_DIR / "problem_solving_history.sqlite"
QUESTION_BANK_PATH = DATA_DIR / "problem_solving_engine_question_bank.csv"
ANSWER_REGISTER_PATH = DATA_DIR / "problem_solving_answer_register.csv"


def ensure_runtime_dirs() -> None:
    for path in (STORAGE_DIR, UPLOADS_DIR, IMPORT_BACKUPS_DIR, OUTPUTS_DIR, DOCS_DIR):
        path.mkdir(parents=True, exist_ok=True)

