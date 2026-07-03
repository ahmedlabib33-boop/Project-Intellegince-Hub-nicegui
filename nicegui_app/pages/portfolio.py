from __future__ import annotations

from nicegui import ui

from nicegui_app.services.metrics_service import MetricsService
from nicegui_app.ui.components import data_table, section_header
from nicegui_app.ui.shell import page_shell


def render() -> None:
    def content() -> None:
        service = MetricsService()
        section_header("Portfolio", "Discovered projects, sector ownership, and source folder identity.")
        with ui.card().classes("pih-card q-pa-md"):
            data_table(service.repo.projects_frame())
        with ui.card().classes("pih-card q-pa-md q-mt-md"):
            section_header("Portfolio Registry", "Calculated from project-owned CSV files.")
            data_table(service.portfolio_registry())
    page_shell("/portfolio", content)

