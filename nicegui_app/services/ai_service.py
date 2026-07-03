from __future__ import annotations

from typing import Any

import pandas as pd

from nicegui_app.core.paths import ANSWER_REGISTER_PATH, PROBLEM_SOLVING_HISTORY_DB_PATH, PROJECTS_DIR, QUESTION_BANK_PATH
from services.evidence_validator import validate_answer
from services.iterative_solver import run_iterative_solver
from services.ollama_client import OllamaClient
from services.problem_solving_rag import (
    append_answer,
    find_similar_questions,
    init_history_db,
    load_answer_register,
    load_question_bank,
    search_project_evidence,
)
from src.construction_system.project_catalog import project_directory


class AIService:
    def question_bank(self) -> pd.DataFrame:
        return load_question_bank(QUESTION_BANK_PATH)

    def answer_register(self) -> pd.DataFrame:
        return load_answer_register(ANSWER_REGISTER_PATH)

    def ollama_status(self) -> dict[str, Any]:
        client = OllamaClient()
        ok, message = client.health()
        return {"available": ok, "message": message, "model": client.model}

    def similar_questions(self, text: str, limit: int = 10) -> pd.DataFrame:
        return find_similar_questions(self.question_bank(), text, limit=limit)

    def evidence(self, project_id: str, query: str, limit: int = 12) -> list[dict[str, Any]]:
        root = project_directory(PROJECTS_DIR, project_id) if project_id else PROJECTS_DIR
        return search_project_evidence(root, query, max_results=limit)

    def solve(self, project_id: str, question: str, use_ollama: bool = True, include_legal: bool = False) -> dict[str, Any]:
        init_history_db(PROBLEM_SOLVING_HISTORY_DB_PATH)
        project_name = project_id or "Portfolio"
        similar = self.similar_questions(question, limit=1)
        question_row = similar.iloc[0].to_dict() if not similar.empty else None
        return run_iterative_solver(
            question=question,
            question_row=question_row,
            project_id=project_id,
            project_name=project_name,
            project_root=project_directory(PROJECTS_DIR, project_id) if project_id else PROJECTS_DIR,
            question_bank=self.question_bank(),
            portfolio=not bool(project_id),
            local_ollama=use_ollama,
            web_research=include_legal,
            fidic_check=include_legal,
            egypt_law_check=include_legal,
        )

    def validate(self, question: str, answer: str, evidence_rows: list[dict[str, Any]]) -> dict[str, Any]:
        return validate_answer(
            question=question,
            answer=answer,
            evidence=evidence_rows,
            legal_refs=[],
            require_project_data=True,
            fidic_enabled=False,
            egypt_law_enabled=False,
        )

    def approve_answer(self, row: dict[str, Any]) -> None:
        append_answer(ANSWER_REGISTER_PATH, row)
