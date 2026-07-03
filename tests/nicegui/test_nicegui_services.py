from __future__ import annotations

from pathlib import Path

import pandas as pd

from nicegui_app.core.security import is_allowed_upload, sanitize_filename
from nicegui_app.repositories.auth_repository import AuthRepository
from nicegui_app.repositories.project_repository import ProjectRepository
from nicegui_app.repositories.sqlite_repository import SQLiteRepository
from nicegui_app.services.ai_service import AIService
from nicegui_app.services.import_service import ImportService
from nicegui_app.services.metrics_service import MetricsService
from nicegui_app.services.parity_service import ParityService
from nicegui_app.services.report_service import ReportService


def test_project_repository_discovers_projects():
    repo = ProjectRepository()
    projects = repo.projects()
    assert projects
    assert all("project_id" in row for row in projects)


def test_metrics_registry_has_real_rows_and_columns():
    registry = MetricsService().portfolio_registry()
    assert not registry.empty
    for column in ["project_id", "Project", "Sector", "Status", "SPI", "CPI", "Source"]:
        assert column in registry.columns


def test_project_tables_are_project_scoped():
    repo = ProjectRepository()
    project_id = str(repo.projects()[0]["project_id"])
    tables = MetricsService(repo).project_tables(project_id)
    assert "activities" in tables
    activities = tables["activities"]
    if not activities.empty:
        assert activities["project_id"].astype(str).eq(project_id).all()


def test_sqlite_repository_reads_schema_and_counts():
    sqlite_repo = SQLiteRepository()
    counts = sqlite_repo.table_counts()
    schema = sqlite_repo.schema()
    assert any(row["table"] == "projects" for row in counts)
    assert any(row["table"] == "projects" and row["column"] == "project_id" for row in schema)


def test_import_validation_detects_template_and_duplicates():
    frame = pd.DataFrame(
        [
            {"activity_id": "A1", "activity_name": "Start", "planned_start": "2026-01-01", "planned_finish": "2026-01-02"},
            {"activity_id": "A1", "activity_name": "Start", "planned_start": "2026-01-01", "planned_finish": "2026-01-02"},
        ]
    )
    result = ImportService().validate(frame, "activities.csv")
    assert result.template_key == "activities"
    assert result.duplicate_rows == 1
    assert result.rows_total == 2


def test_upload_security_helpers():
    assert sanitize_filename("../bad:name.csv") == "_bad_name.csv"
    assert is_allowed_upload("activities.csv")
    assert not is_allowed_upload("script.exe")


def test_report_service_generates_portfolio_outputs():
    service = ReportService()
    assert service.portfolio_excel_bytes().startswith(b"PK")
    assert "Portfolio Command Report" in service.portfolio_html()


def test_ai_service_fallback_contracts_do_not_require_ollama():
    service = AIService()
    status = service.ollama_status()
    assert "available" in status and "model" in status
    assert len(service.question_bank()) > 0
    similar = service.similar_questions("delay and EOT evidence", limit=3)
    assert len(similar) <= 3


def test_auth_repository_read_only_users():
    users = AuthRepository().users()
    assert isinstance(users, list)


def test_parity_report_can_be_written():
    path = ParityService().write_report()
    assert Path(path).exists()
    assert "Feature-Parity Report" in Path(path).read_text(encoding="utf-8")
