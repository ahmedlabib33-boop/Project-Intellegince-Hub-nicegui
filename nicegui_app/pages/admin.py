from __future__ import annotations

import os

import pandas as pd
from nicegui import ui

from nicegui_app.repositories.auth_repository import AuthRepository
from nicegui_app.ui.components import data_table, section_header
from nicegui_app.ui.shell import page_shell


def render() -> None:
    def content() -> None:
        section_header("Administration", "Read-only user/access overview and runtime configuration audit.")
        with ui.card().classes("pih-card q-pa-md"):
            section_header("Users")
            data_table(pd.DataFrame(AuthRepository().users()))
        with ui.card().classes("pih-card q-pa-md q-mt-md"):
            section_header("Environment Protection")
            rows = []
            for key in sorted(os.environ):
                if key.startswith(("PIH_", "PROJECT_HUB_", "OPENAI_", "OLLAMA_")):
                    value = os.environ.get(key, "")
                    rows.append({"key": key, "value": "***SET***" if value else ""})
            data_table(pd.DataFrame(rows))
    page_shell("/admin", content)
