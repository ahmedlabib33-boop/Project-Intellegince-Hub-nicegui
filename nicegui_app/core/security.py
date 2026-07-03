from __future__ import annotations

import re
from pathlib import Path


ALLOWED_UPLOAD_EXTENSIONS = {".csv", ".xlsx", ".xls", ".json", ".txt", ".md", ".docx", ".pdf"}


def sanitize_filename(name: str) -> str:
    cleaned = re.sub(r"[^A-Za-z0-9._ -]+", "_", str(name or "").strip())
    cleaned = re.sub(r"\s+", " ", cleaned).strip(" .")
    return cleaned or "uploaded_file"


def is_allowed_upload(name: str) -> bool:
    return Path(name).suffix.lower() in ALLOWED_UPLOAD_EXTENSIONS


def path_within(child: Path, parent: Path) -> bool:
    try:
        child.resolve().relative_to(parent.resolve())
        return True
    except ValueError:
        return False
