from __future__ import annotations

from pathlib import Path
from typing import Any

import pandas as pd

from nicegui_app.core.paths import PROJECTS_DIR
from src.construction_system.project_catalog import discover_projects, project_data_path, projects_frame


CORE_FILES = {
    "projects": "projects.csv",
    "activities": "activities.csv",
    "contracts": "contracts.csv",
    "cost_items": "cost_items.csv",
    "delay_events": "delay_events.csv",
    "risks": "risks.csv",
    "milestones": "milestones.csv",
    "payments": "payments.csv",
    "progress_updates": "progress_updates.csv",
    "change_orders": "change_orders.csv",
    "claims": "claims.csv",
    "wbs": "wbs.csv",
    "evm": "evm.csv",
    "s_curve": "s_curve.csv",
    "steel_status": "steel_delay_status_mployer_free_issue_material.csv",
    "rfi_status": "rfi_ status.csv",
    "ifc_conflict": "ifc_conflict.csv",
}


class ProjectRepository:
    def __init__(self, projects_root: Path = PROJECTS_DIR):
        self.projects_root = projects_root

    def projects(self) -> list[dict[str, Any]]:
        return discover_projects(self.projects_root)

    def projects_frame(self) -> pd.DataFrame:
        return projects_frame(self.projects_root)

    def read_core_csv(self, project_id: str, key: str) -> pd.DataFrame:
        filename = CORE_FILES[key]
        path = project_data_path(self.projects_root, project_id, "core", filename)
        if not path.exists():
            return pd.DataFrame()
        frame = pd.read_csv(path)
        if "project_id" not in frame.columns:
            frame.insert(0, "project_id", project_id)
        else:
            frame["project_id"] = project_id
        return frame

    def aggregate_core_csv(self, key: str, project_ids: list[str] | None = None) -> pd.DataFrame:
        frames = []
        ids = project_ids or [str(row["project_id"]) for row in self.projects()]
        for project_id in ids:
            frame = self.read_core_csv(project_id, key)
            if not frame.empty:
                frames.append(frame)
        return pd.concat(frames, ignore_index=True, sort=False) if frames else pd.DataFrame()

    def data_path(self, project_id: str, family: str, relative_path: str | Path) -> Path:
        return project_data_path(self.projects_root, project_id, family, relative_path)

