# Risk Register

| Risk | Severity | Mitigation |
|---|---:|---|
| `dashboard.py` mixes UI and business logic | High | Do not import directly; extract pure adapters gradually with parity tests. |
| Full TIA/report parity needs large function extraction | High | Keep Streamlit authoritative until function-level parity is proven. |
| User uploads could overwrite project data | High | Validate, preview, require approval, and create backup before save. |
| AI service unavailable | Medium | Reuse governed fallback; show AI fallback status. |
| Project folders could mix data | High | Use `project_catalog.project_data_path` only. |
| Missing NiceGUI dependency | Medium | Add `nicegui` to requirements and launch scripts. |

