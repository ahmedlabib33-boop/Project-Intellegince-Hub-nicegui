from __future__ import annotations

import pandas as pd
from nicegui import ui

from nicegui_app.repositories.sqlite_repository import SQLiteRepository
from nicegui_app.services.metrics_service import MetricsService
from nicegui_app.services.parity_service import ParityService
from nicegui_app.ui.components import data_table, kpi_card, section_header
from nicegui_app.ui.shell import page_shell


def render() -> None:
    def content() -> None:
        metrics = MetricsService()
        sqlite_repo = SQLiteRepository()
        parity = ParityService(metrics)
        registry = metrics.portfolio_registry()
        section_header("Data Quality & Parity", "Database health, source row counts, migration status, and parity evidence.")
        with ui.grid(columns="repeat(auto-fit, minmax(170px, 1fr))").classes("w-full gap-3"):
            kpi_card("Portfolio Rows", len(registry))
            kpi_card("SQLite Tables", len(sqlite_repo.table_counts()))
            kpi_card("Parity Rows", len(parity.portfolio_parity_rows()))
        with ui.card().classes("pih-card q-pa-md q-mt-md"):
            section_header("SQLite Table Counts")
            data_table(pd.DataFrame(sqlite_repo.table_counts()))
        with ui.card().classes("pih-card q-pa-md q-mt-md"):
            section_header("Feature-Parity Report")
            ui.button("Write Parity Report", icon="fact_check", on_click=lambda: ui.notify(f"Wrote {parity.write_report()}", type="positive")).classes("bg-[var(--pih-gold)] text-black")
            data_table(pd.DataFrame(parity.portfolio_parity_rows()))
    page_shell("/data-quality", content)

