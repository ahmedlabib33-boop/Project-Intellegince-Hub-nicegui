from __future__ import annotations

from nicegui import ui

from nicegui_app.services.import_service import ImportService
from nicegui_app.ui.components import data_table, kpi_card, section_header
from nicegui_app.ui.shell import get_state, page_shell


def render() -> None:
    def content() -> None:
        service = ImportService()
        state = get_state()
        section_header("Data Imports", "Drag-and-drop validation with template detection, warning summary, preview, and explicit approval before save.")

        with ui.card().classes("pih-card q-pa-md"):
            ui.label("Upload CSV, Excel, JSON, TXT, DOCX, or PDF. Only table-like files can be previewed as records. Nothing is saved to project data until approved.").classes("pih-section-note")
            preview_area = ui.column().classes("w-full")

            def on_upload(e):
                content_bytes = e.content.read()
                _, frame = service.read_upload(e.name, content_bytes)
                result = service.validate(frame, e.name)
                preview_area.clear()
                with preview_area:
                    with ui.grid(columns="repeat(auto-fit, minmax(150px, 1fr))").classes("w-full gap-3 q-mt-md"):
                        kpi_card("Total Rows", result.rows_total)
                        kpi_card("Accepted", result.accepted_rows, tone="teal")
                        kpi_card("Rejected", result.rejected_rows)
                        kpi_card("Warnings", result.warning_rows)
                        kpi_card("Duplicates", result.duplicate_rows)
                    ui.label(f"Detected template: {result.template_key}").classes("pih-section-title q-mt-md")
                    for warning in result.warnings:
                        ui.label(f"Warning: {warning}").classes("text-[var(--pih-amber)]")
                    for error in result.errors:
                        ui.label(f"Error: {error}").classes("text-[var(--pih-red)]")
                    data_table(frame.head(25))

                    def save():
                        selected_state = get_state()
                        if not selected_state.project_id:
                            ui.notify("Select a project before saving.", type="warning")
                            return
                        if result.template_key == "unclassified" or result.errors:
                            ui.notify("Resolve validation errors or column mapping before saving.", type="negative")
                            return
                        target = service.save_validated_csv(selected_state.project_id, result.template_key, frame)
                        ui.notify(f"Saved to {target}", type="positive")

                    ui.button("Approve And Save To Active Project", icon="save", on_click=save).classes("bg-[var(--pih-gold)] text-black q-mt-md")

            ui.upload(on_upload=on_upload, auto_upload=True).props("accept=.csv,.xlsx,.xls,.json,.txt,.md,.docx,.pdf").classes("w-full")

    page_shell("/imports", content)

