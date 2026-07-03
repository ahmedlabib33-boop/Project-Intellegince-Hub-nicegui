from __future__ import annotations

from dataclasses import dataclass
from typing import Any

import pandas as pd

from nicegui_app.repositories.project_repository import ProjectRepository


def _num(value: Any, default: float = 0.0) -> float:
    try:
        if pd.isna(value):
            return default
        return float(str(value).replace(",", "").replace("%", "").strip())
    except Exception:
        return default


def _status_from(spi: float | None, cpi: float | None, risk_count: int, delay_days: float) -> str:
    spi_v = spi if spi is not None else 1.0
    cpi_v = cpi if cpi is not None else 1.0
    if spi_v < 0.85 or cpi_v < 0.85 or delay_days > 45 or risk_count >= 5:
        return "High Attention"
    if spi_v < 0.95 or cpi_v < 0.95 or delay_days > 0 or risk_count > 0:
        return "Watch"
    return "On Track"


@dataclass
class PortfolioSnapshot:
    registry: pd.DataFrame
    kpis: dict[str, Any]
    source_notes: list[str]


class MetricsService:
    def __init__(self, repo: ProjectRepository | None = None):
        self.repo = repo or ProjectRepository()

    def portfolio_registry(self) -> pd.DataFrame:
        records = []
        for project in self.repo.projects():
            project_id = str(project.get("project_id", ""))
            project_df = self.repo.read_core_csv(project_id, "projects")
            activities = self.repo.read_core_csv(project_id, "activities")
            evm = self.repo.read_core_csv(project_id, "evm")
            risks = self.repo.read_core_csv(project_id, "risks")
            delays = self.repo.read_core_csv(project_id, "delay_events")
            milestones = self.repo.read_core_csv(project_id, "milestones")
            row = project_df.iloc[0].to_dict() if not project_df.empty else {}

            bac = _num(row.get("contract_value"))
            planned = _num(row.get("planned_progress_percent"))
            actual = _num(row.get("actual_progress_percent"))
            if planned == 0 and not activities.empty and "planned_progress" in activities.columns:
                planned = _num(pd.to_numeric(activities["planned_progress"], errors="coerce").mean())
            if actual == 0 and not activities.empty and "actual_progress" in activities.columns:
                actual = _num(pd.to_numeric(activities["actual_progress"], errors="coerce").mean())

            if not evm.empty:
                pv = _num(pd.to_numeric(evm.get("PV", pd.Series(dtype=float)), errors="coerce").sum())
                ev = _num(pd.to_numeric(evm.get("EV", pd.Series(dtype=float)), errors="coerce").sum())
                ac = _num(pd.to_numeric(evm.get("AC", pd.Series(dtype=float)), errors="coerce").sum())
            else:
                pv = bac * planned / 100 if bac else 0.0
                ev = bac * actual / 100 if bac else 0.0
                costs = self.repo.read_core_csv(project_id, "cost_items")
                ac = _num(pd.to_numeric(costs.get("actual_cost", pd.Series(dtype=float)), errors="coerce").sum()) if not costs.empty else 0.0
            spi = ev / pv if pv else None
            cpi = ev / ac if ac else None
            delay_source = delays.get("Delayed duration after overlap", delays.get("delay_days", pd.Series(dtype=float)))
            delay_days = _num(pd.to_numeric(delay_source, errors="coerce").sum()) if not delays.empty else 0
            risk_count = int(len(risks.index)) if not risks.empty else 0
            critical = int(pd.to_numeric(activities.get("is_critical", pd.Series(dtype=float)), errors="coerce").fillna(0).sum()) if not activities.empty else 0
            status = _status_from(spi, cpi, risk_count, delay_days)
            records.append(
                {
                    "project_id": project_id,
                    "Project": project.get("project_display_name") or project.get("project_name") or project_id,
                    "Sector": project.get("sector_name", "Unassigned"),
                    "Client": row.get("client_name") or project.get("client_name", ""),
                    "Contractor": "SAMCO - NATIONAL",
                    "Status": status,
                    "Planned %": round(planned, 2),
                    "Actual %": round(actual, 2),
                    "SPI": round(spi, 3) if spi is not None else None,
                    "CPI": round(cpi, 3) if cpi is not None else None,
                    "BAC": round(bac, 2),
                    "PV": round(pv, 2),
                    "EV": round(ev, 2),
                    "AC": round(ac, 2),
                    "Delay Days": round(delay_days, 1),
                    "Risks": risk_count,
                    "Milestones": int(len(milestones.index)) if not milestones.empty else 0,
                    "Critical Activities": critical,
                    "Source": "project CSV folders",
                }
            )
        return pd.DataFrame(records)

    def snapshot(self) -> PortfolioSnapshot:
        registry = self.portfolio_registry()
        if registry.empty:
            return PortfolioSnapshot(registry, {"projects": 0}, ["No discovered projects."])
        kpis = {
            "projects": int(len(registry)),
            "high_attention": int(registry["Status"].eq("High Attention").sum()),
            "watch": int(registry["Status"].eq("Watch").sum()),
            "on_track": int(registry["Status"].eq("On Track").sum()),
            "avg_spi": round(float(pd.to_numeric(registry["SPI"], errors="coerce").mean()), 3) if registry["SPI"].notna().any() else None,
            "avg_cpi": round(float(pd.to_numeric(registry["CPI"], errors="coerce").mean()), 3) if registry["CPI"].notna().any() else None,
            "delay_days": round(float(pd.to_numeric(registry["Delay Days"], errors="coerce").sum()), 1),
            "risks": int(pd.to_numeric(registry["Risks"], errors="coerce").sum()),
            "bac": round(float(pd.to_numeric(registry["BAC"], errors="coerce").sum()), 2),
        }
        return PortfolioSnapshot(registry, kpis, ["CSV sources under projects/*/01-data/import_templates", "project_manifest.json discovery"])

    def project_tables(self, project_id: str) -> dict[str, pd.DataFrame]:
        keys = ["projects", "wbs", "activities", "milestones", "s_curve", "evm", "contracts", "payments", "delay_events", "risks", "claims", "steel_status", "rfi_status", "ifc_conflict"]
        return {key: self.repo.read_core_csv(project_id, key) for key in keys}

