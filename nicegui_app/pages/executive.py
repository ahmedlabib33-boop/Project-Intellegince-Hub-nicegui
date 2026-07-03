from __future__ import annotations

import pandas as pd
import plotly.express as px

from nicegui_app.services.metrics_service import MetricsService
from nicegui_app.ui.components import data_table, kpi_card, plotly_chart, section_header, status_chip
from nicegui_app.ui.shell import get_state, page_shell
from nicegui import ui


def render() -> None:
    def content() -> None:
        state = get_state()
        service = MetricsService()
        snapshot = service.snapshot()
        registry = snapshot.registry.copy()
        if state.sector != "All sectors" and not registry.empty:
            registry = registry[registry["Sector"].astype(str).eq(state.sector)]
        if state.project_id and not registry.empty:
            registry = registry[registry["project_id"].astype(str).eq(state.project_id)]
        if state.search and not registry.empty:
            needle = state.search.casefold()
            registry = registry[registry.astype(str).agg(" ".join, axis=1).str.casefold().str.contains(needle, na=False)]

        section_header("Strategic Command Center", "Portfolio health, deteriorating projects, exposed milestones, overdue decisions, and data freshness from real project sources.")
        with ui.grid(columns="repeat(auto-fit, minmax(170px, 1fr))").classes("w-full gap-3"):
            kpi_card("Projects", len(registry) if not registry.empty else 0, "Active filter scope")
            kpi_card("High Attention", int(registry["Status"].eq("High Attention").sum()) if not registry.empty else 0, "Requires management action", "teal")
            kpi_card("Watch", int(registry["Status"].eq("Watch").sum()) if not registry.empty else 0, "Deterioration signal")
            kpi_card("Avg SPI", round(float(pd.to_numeric(registry["SPI"], errors="coerce").mean()), 3) if not registry.empty and registry["SPI"].notna().any() else "N/A", "Schedule performance")
            kpi_card("Avg CPI", round(float(pd.to_numeric(registry["CPI"], errors="coerce").mean()), 3) if not registry.empty and registry["CPI"].notna().any() else "N/A", "Cost performance")
            kpi_card("Delay Days", round(float(pd.to_numeric(registry["Delay Days"], errors="coerce").sum()), 1) if not registry.empty else 0, "EOT exposure signal")

        with ui.grid(columns="minmax(280px, 1.1fr) minmax(320px, 1.4fr)").classes("w-full gap-4 q-mt-md"):
            with ui.card().classes("pih-card q-pa-md"):
                section_header("Attention Queue", "Projects sorted by status, SPI/CPI, delay and risk exposure.")
                if registry.empty:
                    ui.label("No projects match the active filters.").classes("text-[var(--pih-muted)]")
                else:
                    for _, row in registry.sort_values(["Status", "Delay Days"], ascending=[True, False]).head(8).iterrows():
                        with ui.row().classes("w-full items-center justify-between q-py-sm border-b border-[rgba(145,163,183,.12)]"):
                            with ui.column().classes("gap-0"):
                                ui.label(str(row["Project"])).classes("font-semibold")
                                ui.label(f"SPI {row['SPI']} | CPI {row['CPI']} | Delay {row['Delay Days']}d").classes("pih-section-note")
                            status_chip(str(row["Status"]))
            with ui.card().classes("pih-card q-pa-md"):
                section_header("Portfolio Health Matrix", "Source: project CSV folders. Units: SPI/CPI index, bubble size = BAC.")
                if not registry.empty:
                    fig = px.scatter(registry, x="CPI", y="SPI", size="BAC", color="Status", hover_name="Project", color_discrete_map={"On Track": "#22C55E", "Watch": "#F59E0B", "High Attention": "#EF4444"})
                    fig.add_hline(y=1, line_dash="dash", line_color="#94A3B8")
                    fig.add_vline(x=1, line_dash="dash", line_color="#94A3B8")
                    plotly_chart(fig)
                else:
                    ui.label("No chart rows available.").classes("text-[var(--pih-muted)]")

        with ui.grid(columns="1fr 1fr").classes("w-full gap-4 q-mt-md"):
            with ui.card().classes("pih-card q-pa-md"):
                section_header("Sector Exposure", "Project count by sector and status.")
                if not registry.empty:
                    sector = registry.groupby(["Sector", "Status"], as_index=False).size()
                    fig = px.bar(sector, x="Sector", y="size", color="Status", barmode="stack", color_discrete_map={"On Track": "#22C55E", "Watch": "#F59E0B", "High Attention": "#EF4444"})
                    plotly_chart(fig)
            with ui.card().classes("pih-card q-pa-md"):
                section_header("Data Freshness & Source")
                for note in snapshot.source_notes:
                    ui.label(note).classes("pih-section-note")
                ui.label(f"Active filters: project={state.project_id or 'All'} sector={state.sector} period={state.period}").classes("pih-section-note")

        with ui.card().classes("pih-card q-pa-md q-mt-md"):
            section_header("Portfolio Registry", "Drill-down source for executive KPIs.")
            data_table(registry)

    page_shell("/", content)

