from __future__ import annotations

import pandas as pd
from nicegui import ui

from nicegui_app.services.ai_service import AIService
from nicegui_app.ui.components import data_table, kpi_card, section_header
from nicegui_app.ui.shell import get_state, page_shell


def render() -> None:
    def content() -> None:
        service = AIService()
        state = get_state()
        status = service.ollama_status()
        section_header("AI Assistant", "Evidence-first project-controls assistant with Ollama fallback and source visibility.")
        with ui.grid(columns="repeat(auto-fit, minmax(180px, 1fr))").classes("w-full gap-3"):
            kpi_card("Ollama", "Available" if status["available"] else "Fallback", status["model"])
            kpi_card("Question Bank", len(service.question_bank()), "Master CSV")
            kpi_card("Answer Register", len(service.answer_register()), "Separate approved answers")
        with ui.card().classes("pih-card q-pa-md q-mt-md"):
            question = ui.textarea("Question", placeholder="Ask about progress, schedule, delay, cost, risk, EOT, claims, or decisions.").classes("w-full")
            with ui.row().classes("gap-4"):
                use_ollama = ui.checkbox("Use local Ollama when available", value=True)
                include_legal = ui.checkbox("Include public legal/FIDIC search terms", value=False)
            output = ui.column().classes("w-full q-mt-md")

            def solve():
                output.clear()
                text = (question.value or "").strip()
                if not text:
                    ui.notify("Enter a question first.", type="warning")
                    return
                project_id = state.project_id
                with output:
                    ui.label("Similar question-bank items").classes("pih-section-title")
                    data_table(service.similar_questions(text, limit=8))
                    ui.label("Evidence cards").classes("pih-section-title q-mt-md")
                    evidence = service.evidence(project_id, text, limit=8) if project_id else []
                    data_table(pd.DataFrame(evidence))
                    ui.label("Generated answer").classes("pih-section-title q-mt-md")
                    try:
                        result = service.solve(project_id, text, bool(use_ollama.value), bool(include_legal.value))
                        answer = result.get("answer") or result.get("final_answer") or str(result)
                        ui.markdown(str(answer)).classes("pih-card-soft q-pa-md")
                    except Exception as exc:
                        ui.label(f"AI fallback failed safely: {exc}").classes("text-[var(--pih-red)]")

            ui.button("Generate Evidence-Based Answer", icon="psychology", on_click=solve).classes("bg-[var(--pih-gold)] text-black")
    page_shell("/ai", content)

