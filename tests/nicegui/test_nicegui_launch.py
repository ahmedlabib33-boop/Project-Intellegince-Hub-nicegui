from __future__ import annotations


def test_nicegui_main_imports():
    import nicegui_app.main as main

    assert main.config.title


def test_health_function():
    import nicegui_app.main as main

    assert main.health()["status"] == "ok"
