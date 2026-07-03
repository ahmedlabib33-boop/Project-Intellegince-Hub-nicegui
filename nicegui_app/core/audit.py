from __future__ import annotations

import json
from datetime import datetime, timezone
from typing import Any

from .paths import AUDIT_LOG_PATH, ensure_runtime_dirs


def audit_event(action: str, actor: str = "local-user", **payload: Any) -> None:
    ensure_runtime_dirs()
    record = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "actor": actor,
        "action": action,
        "payload": payload,
    }
    with AUDIT_LOG_PATH.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(record, ensure_ascii=True, default=str) + "\n")

