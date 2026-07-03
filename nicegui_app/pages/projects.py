from __future__ import annotations

from nicegui import ui

from nicegui_app.services.metrics_service import MetricsService
from nicegui_app.ui.components import data_table, kpi_card, section_header
from nicegui_app.ui.shell import get_state, page_shell


PAGE_TABLES = {
    "/projects": ["projects", "wbs", "activities", "milestones"],
    "/schedule": ["activities", "wbs", "s_curve", "evm", "milestones"],
    "/delay-tia": ["delay_events", "activities", "claims"],
    "/risks": ["risks", "steel_status", "rfi_status", "ifc_conflict"],
    "/commercial": ["contracts", "payments", "claims"],
}


def render(active_path: str = "/projects") -> None:
    def content() -> None:
        state = get_state()
        service = MetricsService()
        projects = service.repo.projects()
        project_id = state.project_id or (str(projects[0]["project_id"]) if projects else "")
        title = {
            "/projects": "Project Details",
            "/schedule": "Schedule & Progress",
            "/delay-tia": "Delay & Time Impact Analysis",
            "/risks": "Risks & Early Warnings",
            "/commercial": "Commercial & Claims",
        }.get(active_path, "Project Details")
        section_header(title, "Project-scoped views reuse existing CSV folders and project identity rules.")
        if not project_id:
            ui.label("No project discovered.").classes("text-[var(--pih-muted)]")
            return
        tables = service.project_tables(project_id)
        with ui.grid(columns="repeat(auto-fit, minmax(170px, 1fr))").classes("w-full gap-3"):
            for key in PAGE_TABLES.get(active_path, []):
                frame = tables.get(key)
                kpi_card(key.replace("_", " ").title(), len(frame.index) if frame is not None else 0, project_id)
        for key in PAGE_TABLES.get(active_path, []):
            with ui.card().classes("pih-card q-pa-md q-mt-md"):
                section_header(key.replace("_", " ").title(), f"Source: {key}.csv where available. Active project: {project_id}")
                data_table(tables.get(key))
    page_shell(active_path, content)

