from __future__ import annotations

import sqlite3
from pathlib import Path
from typing import Any

from nicegui_app.core.paths import AUTH_DB_PATH


class AuthRepository:
    def __init__(self, db_path: Path = AUTH_DB_PATH):
        self.db_path = db_path

    def users(self) -> list[dict[str, Any]]:
        if not self.db_path.exists():
            return []
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        try:
            rows = conn.execute(
                "select id, username, email, full_name, role, is_active, access_sections, last_login_at from users order by id"
            ).fetchall()
            return [dict(row) for row in rows]
        finally:
            conn.close()

