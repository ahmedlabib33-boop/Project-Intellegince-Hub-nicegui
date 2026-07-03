# Data Flow Map

```mermaid
flowchart TD
  Projects["projects/* project folders"] --> Catalog["project_catalog.discover_projects"]
  Catalog --> Repo["nicegui_app ProjectRepository"]
  Repo --> Metrics["MetricsService"]
  Metrics --> Dashboard["NiceGUI Executive Dashboard"]
  Repo --> Pages["Project route tables"]
  Uploads["User uploads"] --> ImportService["ImportService validation"]
  ImportService --> Approval["Explicit user approval"]
  Approval --> ProjectCSV["Project-owned CSV backup + save"]
  SQLite["construction_system.db"] --> SQLiteRepo["SQLiteRepository"]
  SQLiteRepo --> DataQuality["Data Quality route"]
  QBank["problem_solving_engine_question_bank.csv"] --> AIService["AIService"]
  ProjectEvidence["Project evidence files"] --> AIService
  AIService --> Assistant["AI Assistant route"]
  Reports["reports/ and 11-outputs"] --> ReportService["ReportService"]
  ReportService --> ReportsPage["Reports route"]
```

