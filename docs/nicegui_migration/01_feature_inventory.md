# Feature Inventory

| Existing Feature | Source Module | Input | Processing Logic | Output | New NiceGUI Module | Migration Status | Test Status |
|---|---|---|---|---|---|---|---|
| Authentication/user list | `auth.py`, auth SQLite | username, roles, access sections | SQLite-backed account rules | session/user access | `nicegui_app/repositories/auth_repository.py`, `pages/admin.py` | Read-only migrated | Covered by repository test |
| Portfolio project discovery | `project_catalog.py` | `projects/` folders | manifest discovery and stable IDs | project registry | `ProjectRepository`, `MetricsService` | Migrated | Covered |
| Executive dashboard KPIs | `dashboard.py`, CSV sources | project CSVs | BAC/PV/EV/AC, SPI/CPI, risk/delay aggregation | KPI cards, charts | `pages/executive.py` | Migrated with adapter | Partial parity |
| Project detail tables | CSV loader/project folders | core CSVs | project-scoped table loading | WBS/activity/milestone views | `pages/projects.py` | Migrated | Covered |
| Schedule and progress | CSVs/EVM | activities, WBS, EVM, S-curve | source table views and portfolio KPIs | schedule views | `pages/projects.py` | Migrated | Covered |
| Delay and TIA | `steel_delay_tia.py`, `dashboard.py` | delay CSVs, schedules, evidence | delay/event calculations | delay/TIA views/reports | `pages/projects.py`, future TIA service extraction | Partial | Documented |
| Risks and early warnings | risks/steel/RFI/IFC CSVs | project CSVs | risk counts and source tables | risk views | `pages/projects.py` | Migrated | Covered |
| Commercial/claims | `contract_claims_center.py`, CSVs | contracts/payments/claims/evidence | clause and claim services | commercial views | `pages/projects.py`, future claims UI | Partial | Documented |
| Data imports | `importers.py`, CSV workflows | CSV/Excel | validation, aliases, DB/file writes | updated project CSV/DB | `ImportService`, `pages/imports.py` | Migrated with approval workflow | Covered |
| Reports/exports | `reports/*`, `dashboard.py` | DB/CSV/template data | HTML/DOCX/PPTX/XLSX/PDF builders | report files/downloads | `ReportService`, `pages/reports.py` | Inventory + portfolio exports migrated | Covered |
| Problem Solving Engine | `modules/problem_solving_engine.py`, `services/*` | question bank, project evidence, Ollama | RAG, validation, fallback answer | answer/history/export | `AIService`, `pages/ai.py` | Migrated service reuse | Covered |
| Data quality/export center | `premium_platform.py` | uploaded/source tables | validation and export packaging | reports/ZIP/charts | `pages/data_quality.py` | Initial migrated | Covered |

