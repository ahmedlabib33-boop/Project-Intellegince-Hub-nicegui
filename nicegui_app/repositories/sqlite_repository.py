from __future__ import annotations

import sqlite3
from contextlib import contextmanager
from pathlib import Path
from typing import Iterator

from nicegui_app.core.paths import CONSTRUCTION_DB_PATH


class SQLiteRepository:
    def __init__(self, db_path: Path = CONSTRUCTION_DB_PATH):
        self.db_path = db_path

    @contextmanager
    def connect(self) -> Iterator[sqlite3.Connection]:
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        try:
            yield conn
            conn.commit()
        except Exception:
            conn.rollback()
            raise
        finally:
            conn.close()

    def table_counts(self) -> list[dict[str, object]]:
        if not self.db_path.exists():
            return []
        with self.connect() as conn:
            tables = conn.execute(
                "select name from sqlite_master where type='table' and name not like 'sqlite_%' order by name"
            ).fetchall()
            rows = []
            for table in tables:
                name = str(table["name"])
                count = conn.execute(f'SELECT COUNT(*) AS c FROM "{name}"').fetchone()["c"]
                rows.append({"table": name, "rows": int(count)})
            return rows

    def schema(self) -> list[dict[str, object]]:
        if not self.db_path.exists():
            return []
        with self.connect() as conn:
            tables = conn.execute(
                "select name from sqlite_master where type='table' and name not like 'sqlite_%' order by name"
            ).fetchall()
            rows = []
            for table in tables:
                name = str(table["name"])
                for col in conn.execute(f'PRAGMA table_info("{name}")').fetchall():
                    rows.append({"table": name, "column": col["name"], "type": col["type"], "pk": col["pk"]})
            return rows

