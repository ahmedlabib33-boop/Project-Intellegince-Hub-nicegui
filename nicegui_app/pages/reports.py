from __future__ import annotations

import pandas as pd
from nicegui import ui

from nicegui_app.services.report_service import ReportService
from nicegui_app.ui.components import data_table, section_header
from nicegui_app.ui.shell import page_shell


def render() -> None:
    def content() -> None:
        service = ReportService()
        section_header("Reports & Exports", "Preserves existing output formats and adds NiceGUI portfolio exports.")
        with ui.card().classes("pih-card q-pa-md"):
            section_header("Generate Portfolio Outputs")
            ui.button("Save Portfolio HTML", icon="article", on_click=lambda: ui.notify(f"Saved {service.save_portfolio_html()}", type="positive")).classes("bg-[var(--pih-gold)] text-black")
            ui.button(
                "Download Portfolio Excel",
                icon="download",
                on_click=lambda: ui.download.content(
                    service.portfolio_excel_bytes(),
                    "nicegui_portfolio_registry.xlsx",
                ),
            ).classes("q-ml-sm")
        with ui.card().classes("pih-card q-pa-md q-mt-md"):
            section_header("Existing Report Inventory", "Files under reports/ and 11-outputs/.")
            data_table(pd.DataFrame(service.existing_reports()))
    page_shell("/reports", content)
