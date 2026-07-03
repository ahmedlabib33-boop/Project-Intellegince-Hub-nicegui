from __future__ import annotations

from typing import Any

import pandas as pd
import plotly.express as px
from nicegui import ui


def section_header(title: str, note: str = ""):
    with ui.row().classes("w-full items-end justify-between q-mb-sm"):
        with ui.column().classes("gap-1"):
            ui.label(title).classes("pih-section-title")
            if note:
                ui.label(note).classes("pih-section-note")


def kpi_card(label: str, value: Any, note: str = "", tone: str = "gold"):
    with ui.card().classes("pih-card q-pa-md min-h-[116px]"):
        ui.label(label).classes("pih-kpi-label")
        tone_class = "pih-teal" if tone == "teal" else "pih-gold"
        ui.label(str(value if value is not None else "N/A")).classes(f"pih-kpi-value {tone_class}")
        if note:
            ui.label(note).classes("pih-kpi-note")


def status_chip(label: str):
    tone = "neutral"
    value = str(label).lower()
    if "track" in value or "available" in value or "ok" in value:
        tone = "good"
    elif "watch" in value or "partial" in value or "pending" in value:
        tone = "warn"
    elif "high" in value or "error" in value or "critical" in value:
        tone = "bad"
    ui.html(f"<span class='pih-status {tone}'>{label}</span>")


def data_table(frame: pd.DataFrame | None, max_rows: int = 500):
    if frame is None or frame.empty:
        ui.label("No data available for the active filters.").classes("text-[var(--pih-muted)]")
        return None
    safe = frame.head(max_rows).fillna("").astype(str)
    columns = [{"name": col, "label": col, "field": col, "sortable": True, "align": "left"} for col in safe.columns]
    return ui.table(columns=columns, rows=safe.to_dict(orient="records"), pagination=15).classes("w-full")


def plotly_chart(fig):
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font={"color": "#E5EDF5"},
        margin={"l": 28, "r": 18, "t": 48, "b": 36},
        legend={"font": {"color": "#E5EDF5"}},
    )
    return ui.plotly(fig).classes("w-full")


def bar_chart(frame: pd.DataFrame, x: str, y: str, title: str, color: str | None = None):
    if frame.empty or x not in frame.columns or y not in frame.columns:
        ui.label("Chart source has no rows for the active filters.").classes("text-[var(--pih-muted)]")
        return None
    fig = px.bar(frame, x=x, y=y, color=color, title=title, color_discrete_sequence=["#D6A84F", "#1FB6A6", "#64748B", "#F59E0B"])
    return plotly_chart(fig)

