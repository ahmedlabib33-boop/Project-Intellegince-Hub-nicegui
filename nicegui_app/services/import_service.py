from __future__ import annotations

import shutil
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path
from typing import Any

import pandas as pd

from nicegui_app.core.audit import audit_event
from nicegui_app.core.paths import IMPORT_BACKUPS_DIR, UPLOADS_DIR, ensure_runtime_dirs
from nicegui_app.core.security import is_allowed_upload, sanitize_filename
from nicegui_app.repositories.project_repository import CORE_FILES, ProjectRepository


@dataclass
class ImportValidationResult:
    file_name: str
    template_key: str
    rows_total: int
    accepted_rows: int
    rejected_rows: int
    warning_rows: int
    duplicate_rows: int
    missing_columns: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)
    errors: list[str] = field(default_factory=list)
    preview: list[dict[str, Any]] = field(default_factory=list)


class ImportService:
    def __init__(self, repo: ProjectRepository | None = None):
        self.repo = repo or ProjectRepository()

    def read_upload(self, name: str, content: bytes) -> tuple[Path, pd.DataFrame]:
        ensure_runtime_dirs()
        safe_name = sanitize_filename(name)
        if not is_allowed_upload(safe_name):
            raise ValueError(f"Unsupported upload type: {Path(safe_name).suffix}")
        path = UPLOADS_DIR / f"{datetime.now().strftime('%Y%m%d_%H%M%S')}_{safe_name}"
        path.write_bytes(content)
        suffix = path.suffix.lower()
        if suffix == ".csv":
            frame = pd.read_csv(path)
        elif suffix in {".xlsx", ".xls"}:
            frame = pd.read_excel(path)
        elif suffix == ".json":
            frame = pd.read_json(path)
        else:
            frame = pd.DataFrame({"line": path.read_text(encoding="utf-8", errors="replace").splitlines()})
        audit_event("upload_received", file_name=safe_name, path=str(path), rows=len(frame))
        return path, frame

    def detect_template(self, frame: pd.DataFrame, file_name: str = "") -> str:
        name = Path(file_name).name.lower()
        for key, filename in CORE_FILES.items():
            if filename.lower() in name:
                return key
        cols = {str(col).strip().lower().replace(" ", "_") for col in frame.columns}
        scores = {
            "activities": {"activity_id", "activity_name", "planned_start", "planned_finish"},
            "evm": {"bac", "pv", "ev", "ac"},
            "risks": {"risk_id", "risk_title", "probability"},
            "delay_events": {"activity_id", "delay_days", "responsibility", "primary_event_id"},
            "contracts": {"contract_id", "contractor", "original_value"},
            "payments": {"payment", "invoice_no", "paid_amount"},
            "wbs": {"wbs_code", "wbs_name"},
        }
        best_key = "unclassified"
        best_score = 0
        for key, expected in scores.items():
            score = len(cols.intersection(expected))
            if score > best_score:
                best_key = key
                best_score = score
        return best_key

    def validate(self, frame: pd.DataFrame, file_name: str = "") -> ImportValidationResult:
        template_key = self.detect_template(frame, file_name)
        warnings: list[str] = []
        errors: list[str] = []
        if frame.empty:
            errors.append("File has no data rows.")
        if template_key == "unclassified":
            warnings.append("Template could not be identified. Use column mapping before saving.")
        duplicate_rows = int(frame.duplicated().sum()) if not frame.empty else 0
        warning_rows = duplicate_rows
        if duplicate_rows:
            warnings.append(f"{duplicate_rows} duplicate rows detected.")
        for col in frame.columns:
            if "date" in str(col).lower():
                parsed = pd.to_datetime(frame[col], errors="coerce")
                bad = int(frame[col].notna().sum() - parsed.notna().sum())
                if bad:
                    warning_rows += bad
                    warnings.append(f"{bad} invalid date value(s) in {col}.")
        preview = frame.head(25).fillna("").astype(str).to_dict(orient="records")
        return ImportValidationResult(
            file_name=file_name,
            template_key=template_key,
            rows_total=int(len(frame)),
            accepted_rows=max(len(frame), 0),
            rejected_rows=0,
            warning_rows=warning_rows,
            duplicate_rows=duplicate_rows,
            warnings=warnings,
            errors=errors,
            preview=preview,
        )

    def save_validated_csv(self, project_id: str, template_key: str, frame: pd.DataFrame, actor: str = "local-user") -> Path:
        if template_key not in CORE_FILES:
            raise ValueError("Only identified core CSV templates can be saved.")
        target = self.repo.data_path(project_id, "core", CORE_FILES[template_key])
        target.parent.mkdir(parents=True, exist_ok=True)
        ensure_runtime_dirs()
        if target.exists():
            backup = IMPORT_BACKUPS_DIR / f"{datetime.now().strftime('%Y%m%d_%H%M%S')}_{project_id}_{target.name}"
            shutil.copy2(target, backup)
        frame.to_csv(target, index=False)
        audit_event("import_saved", actor=actor, project_id=project_id, template_key=template_key, rows=len(frame), target=str(target))
        return target

