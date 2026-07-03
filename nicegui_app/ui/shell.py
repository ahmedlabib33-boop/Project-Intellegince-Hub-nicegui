from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
from typing import Any

from nicegui import app, ui

from nicegui_app.core.config import load_config
from nicegui_app.core.theme import GLOBAL_CSS
from nicegui_app.services.ai_service import AIService
from nicegui_app.services.metrics_service import MetricsService


NAV_ITEMS = [
    ("Executive", "/"),
    ("Portfolio", "/portfolio"),
    ("Projects", "/projects"),
    ("Schedule", "/schedule"),
    ("Delay & TIA", "/delay-tia"),
    ("Risks", "/risks"),
    ("Commercial", "/commercial"),
    ("Imports", "/imports"),
    ("Reports", "/reports"),
    ("AI Assistant", "/ai"),
    ("Data Quality", "/data-quality"),
    ("Admin", "/admin"),
]


@dataclass
class ShellState:
    project_id: str = ""
    sector: str = "All sectors"
    period: str = "Current"
    search: str = ""


def get_state() -> ShellState:
    raw = app.storage.user.setdefault("shell_state", {})
    return ShellState(**{**ShellState().__dict__, **raw})


def set_state(**kwargs: Any) -> None:
    state = get_state().__dict__
    state.update(kwargs)
    app.storage.user["shell_state"] = state


def page_shell(active_path: str, content: Callable[[], None]) -> None:
    config = load_config()
    metrics = MetricsService()
    projects = metrics.repo.projects_frame()
    ai_status = AIService().ollama_status()
    ui.add_head_html("<meta name='viewport' content='width=device-width, initial-scale=1'>")
    ui.add_css(GLOBAL_CSS)
    state = get_state()

    with ui.header().classes("pih-topbar"):
        with ui.row().classes("w-full items-center no-wrap q-px-md gap-4"):
            with ui.column().classes("gap-0 min-w-[230px]"):
                ui.label(config.title).classes("pih-title")
                ui.label(config.subtitle).classes("pih-subtitle")
            project_options = {"": "All Projects"}
            if not projects.empty:
                project_options.update({str(row["project_id"]): str(row.get("project_display_name") or row.get("project_name") or row["project_id"]) for _, row in projects.iterrows()})
            ui.select(project_options, value=state.project_id, label="Project").props("dense outlined").classes("pih-select min-w-[220px]").on_value_change(lambda e: set_state(project_id=e.value))
            sectors = ["All sectors"] + sorted(projects["sector_name"].dropna().astype(str).unique().tolist()) if not projects.empty and "sector_name" in projects.columns else ["All sectors"]
            ui.select(sectors, value=state.sector if state.sector in sectors else "All sectors", label="Sector").props("dense outlined").classes("pih-select min-w-[170px]").on_value_change(lambda e: set_state(sector=e.value))
            ui.select(["Current", "This week", "This month", "Custom"], value=state.period, label="Period").props("dense outlined").classes("pih-select min-w-[150px]").on_value_change(lambda e: set_state(period=e.value))
            ui.input("Global search", value=state.search).props("dense outlined clearable").classes("pih-command-input grow").on_value_change(lambda e: set_state(search=e.value or ""))
            ui.icon("notifications").classes("text-[var(--pih-gold)] text-xl")
            ui.icon("help").classes("text-[var(--pih-muted)] text-xl")
            ui.label("AI OK" if ai_status["available"] else "AI Fallback").classes("pih-status good" if ai_status["available"] else "pih-status warn")

    with ui.left_drawer(value=True).classes("pih-rail q-pa-sm").props("width=248 bordered"):
        logo = metrics.repo.projects_root.parent / "assets" / "logo.png"
        if logo.exists():
            ui.image(str(logo.resolve())).classes("w-16 q-mx-auto q-mt-sm")
        else:
            ui.label("PIH").classes("pih-title q-pa-md")
        ui.separator().classes("q-my-md bg-[rgba(214,168,79,.24)]")
        for label, path in NAV_ITEMS:
            item = ui.link(label, path).classes("block q-pa-sm rounded text-[var(--pih-text)] no-underline")
            if path == active_path:
                item.classes("bg-[rgba(214,168,79,.16)] text-[var(--pih-gold)]")
        ui.separator().classes("q-my-md bg-[rgba(214,168,79,.24)]")
        ui.label("Connection: Local").classes("pih-section-note")
        ui.label("Data: project CSV + SQLite").classes("pih-section-note")

    with ui.page_sticky(position="bottom-right", x_offset=18, y_offset=18):
        ui.button(icon="smart_toy", on_click=lambda: ui.navigate.to("/ai")).props("round").classes("bg-[var(--pih-gold)] text-black")

    with ui.element("main").classes("pih-page"):
        content()

