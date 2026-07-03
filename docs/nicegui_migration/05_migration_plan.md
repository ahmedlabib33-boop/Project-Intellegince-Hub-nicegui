# Migration Plan

1. Keep Streamlit source files unchanged.
2. Add NiceGUI as a separate `nicegui_app` package.
3. Route all new UI through `nicegui_app/main.py`.
4. Reuse existing stable business modules where import-safe.
5. Avoid importing `dashboard.py` directly.
6. Back up project CSVs before approved import writes.
7. Generate parity evidence under `docs/nicegui_migration/feature_parity_report.md`.
8. Retire Streamlit only after all partial parity rows are resolved.

