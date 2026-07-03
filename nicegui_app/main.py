from __future__ import annotations

from nicegui import app, ui

from nicegui_app.core.config import load_config
from nicegui_app.core.paths import ensure_runtime_dirs
from nicegui_app.pages import admin, ai, data_quality, executive, imports, portfolio, projects, reports


ensure_runtime_dirs()
config = load_config()


@ui.page("/")
def executive_page():
    executive.render()


@ui.page("/portfolio")
def portfolio_page():
    portfolio.render()


@ui.page("/projects")
def projects_page():
    projects.render("/projects")


@ui.page("/schedule")
def schedule_page():
    projects.render("/schedule")


@ui.page("/delay-tia")
def delay_tia_page():
    projects.render("/delay-tia")


@ui.page("/risks")
def risks_page():
    projects.render("/risks")


@ui.page("/commercial")
def commercial_page():
    projects.render("/commercial")


@ui.page("/imports")
def imports_page():
    imports.render()


@ui.page("/reports")
def reports_page():
    reports.render()


@ui.page("/ai")
def ai_page():
    ai.render()


@ui.page("/data-quality")
def data_quality_page():
    data_quality.render()


@ui.page("/admin")
def admin_page():
    admin.render()


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok", "app": config.title}


def run() -> None:
    ui.run(
        title=config.title,
        host=config.host,
        port=config.port,
        reload=False,
        storage_secret=config.storage_secret,
        show=False,
    )


if __name__ in {"__main__", "__mp_main__"}:
    run()

