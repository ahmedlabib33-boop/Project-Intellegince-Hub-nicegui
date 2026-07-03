# Existing System Audit

Audit date: 2026-07-03

## Entry Points

| Purpose | File | Current Framework |
|---|---|---|
| Main dashboard | `dashboard.py` | Streamlit |
| Compatibility entry | `app.py` | Imports Streamlit dashboard |
| Owner admin console | `admin_app.py` | Streamlit |
| Additive NiceGUI migration | `nicegui_app/main.py` | NiceGUI |

## Core Source Modules

- Authentication and roles: `auth.py`, `runtime/project_intelligence_hub_mobile_auth.sqlite`.
- Project discovery and isolation: `src/construction_system/project_catalog.py`.
- CSV loading: `src/construction_system/csv_loader.py`, `csv_integration.py`, `evm_loader.py`.
- SQLite schema and analytics: `src/construction_system/database.py`, `analytics.py`.
- Delay/TIA calculations: `src/construction_system/steel_delay_tia.py` and TIA functions currently in `dashboard.py`.
- Contract and claims: `contract_claims_center.py`, `src/construction_system/contract_matcher.py`.
- AI gateway and local solver: `src/construction_system/openai_gateway.py`, `services/*`.
- Reports: `reports/tia_director_pack_generator.py`, `reports/word_template_exporter.py`, report builders in `dashboard.py`.

## Databases

- `construction_system.db`: project controls, contract, claim, risk, activity, report-output, and AI run tables.
- `runtime/project_intelligence_hub_mobile_auth.sqlite`: users and role/access data.
- `storage/problem_solving_history.sqlite`: Problem Solving Engine history.

## Project Data

Project-owned sources are under `projects/<sector>/<project>/` and use stable `project_id` from `project_manifest.json` / `project.json`. Core CSV data lives under `01-data/import_templates`.

## Known Architecture Risk

`dashboard.py` contains Streamlit UI and pure calculation/report logic in one large module. The NiceGUI migration must not import `dashboard.py` directly because importing it executes Streamlit page configuration and UI code. Any required logic must be extracted or adapted with parity tests.

