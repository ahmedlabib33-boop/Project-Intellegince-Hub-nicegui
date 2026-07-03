from __future__ import annotations

import os
from dataclasses import dataclass


@dataclass(frozen=True)
class AppConfig:
    title: str = "Projects Intelligence Hub"
    subtitle: str = "Premium Strategic Command Center"
    host: str = "127.0.0.1"
    port: int = 18765
    storage_secret: str = "project-intelligence-hub-nicegui-local"
    auth_required: bool = False


def load_config() -> AppConfig:
    return AppConfig(
        title=os.getenv("PIH_NICEGUI_TITLE", "Projects Intelligence Hub"),
        subtitle=os.getenv("PIH_NICEGUI_SUBTITLE", "Premium Strategic Command Center"),
        host=os.getenv("PIH_NICEGUI_HOST", "127.0.0.1"),
        port=int(os.getenv("PIH_NICEGUI_PORT", "18765")),
        storage_secret=os.getenv("PIH_NICEGUI_STORAGE_SECRET", "project-intelligence-hub-nicegui-local"),
        auth_required=os.getenv("PIH_NICEGUI_AUTH_REQUIRED", "0").strip().lower() in {"1", "true", "yes", "on"},
    )

