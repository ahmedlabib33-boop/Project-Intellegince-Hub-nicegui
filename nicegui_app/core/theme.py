from __future__ import annotations


TOKENS = {
    "navy": "#050A0F",
    "graphite": "#101820",
    "panel": "#151F2C",
    "panel_2": "#1B2735",
    "gold": "#D6A84F",
    "teal": "#1FB6A6",
    "green": "#22C55E",
    "amber": "#F59E0B",
    "red": "#EF4444",
    "grey": "#94A3B8",
    "text": "#E5EDF5",
    "muted": "#91A3B7",
    "line": "rgba(214,168,79,.22)",
}


GLOBAL_CSS = f"""
:root {{
  --pih-navy: {TOKENS['navy']};
  --pih-graphite: {TOKENS['graphite']};
  --pih-panel: {TOKENS['panel']};
  --pih-panel-2: {TOKENS['panel_2']};
  --pih-gold: {TOKENS['gold']};
  --pih-teal: {TOKENS['teal']};
  --pih-green: {TOKENS['green']};
  --pih-amber: {TOKENS['amber']};
  --pih-red: {TOKENS['red']};
  --pih-grey: {TOKENS['grey']};
  --pih-text: {TOKENS['text']};
  --pih-muted: {TOKENS['muted']};
  --pih-line: {TOKENS['line']};
}}
body {{
  background: radial-gradient(circle at top left, rgba(214,168,79,.10), transparent 28%),
              linear-gradient(145deg, var(--pih-navy), #07101A 55%, #0B1018);
  color: var(--pih-text);
  font-family: Inter, ui-sans-serif, system-ui, -apple-system, BlinkMacSystemFont, "Segoe UI", sans-serif;
  letter-spacing: 0;
}}
.q-page, .q-layout, .nicegui-content {{ background: transparent !important; }}
.pih-shell {{ min-height: 100vh; color: var(--pih-text); }}
.pih-topbar {{
  min-height: 72px; background: rgba(5,10,15,.92); border-bottom: 1px solid var(--pih-line);
  backdrop-filter: blur(16px); box-shadow: 0 16px 40px rgba(0,0,0,.25);
}}
.pih-rail {{
  background: linear-gradient(180deg, rgba(16,24,32,.98), rgba(5,10,15,.98));
  border-right: 1px solid var(--pih-line);
}}
.pih-title {{ font-size: 22px; font-weight: 850; color: var(--pih-text); line-height: 1.05; }}
.pih-subtitle {{ color: var(--pih-muted); font-size: 12px; font-weight: 650; text-transform: uppercase; }}
.pih-card {{
  background: linear-gradient(145deg, rgba(21,31,44,.96), rgba(16,24,32,.98));
  border: 1px solid rgba(214,168,79,.18); border-radius: 8px; box-shadow: 0 18px 38px rgba(0,0,0,.25);
}}
.pih-card-soft {{
  background: rgba(21,31,44,.72); border: 1px solid rgba(145,163,183,.16);
  border-radius: 8px; box-shadow: 0 12px 28px rgba(0,0,0,.18);
}}
.pih-kpi-label {{ color: var(--pih-muted); font-size: 11px; font-weight: 800; text-transform: uppercase; }}
.pih-kpi-value {{ color: var(--pih-text); font-size: 27px; font-weight: 900; line-height: 1.08; }}
.pih-kpi-note {{ color: var(--pih-muted); font-size: 12px; }}
.pih-gold {{ color: var(--pih-gold); }}
.pih-teal {{ color: var(--pih-teal); }}
.pih-status {{
  border-radius: 999px; padding: 5px 9px; font-size: 11px; font-weight: 850;
  border: 1px solid rgba(255,255,255,.12);
}}
.pih-status.good {{ color: #BAF7D0; background: rgba(34,197,94,.13); }}
.pih-status.warn {{ color: #FFE4A3; background: rgba(245,158,11,.13); }}
.pih-status.bad {{ color: #FFC4C4; background: rgba(239,68,68,.13); }}
.pih-status.neutral {{ color: #D7DEE8; background: rgba(148,163,184,.12); }}
.pih-command-input .q-field__control, .pih-select .q-field__control {{
  background: rgba(255,255,255,.055) !important; border: 1px solid rgba(214,168,79,.16);
  border-radius: 8px !important; color: var(--pih-text);
}}
.q-table__container {{
  background: rgba(21,31,44,.84) !important; color: var(--pih-text) !important;
  border: 1px solid rgba(145,163,183,.16); border-radius: 8px;
}}
.q-table th {{ color: var(--pih-gold); font-size: 11px; text-transform: uppercase; }}
.q-table td {{ color: var(--pih-text); font-size: 12px; }}
.q-table tbody tr:nth-child(even) {{ background: rgba(255,255,255,.025); }}
.pih-page {{ padding: 22px; max-width: 1680px; margin: 0 auto; }}
.pih-section-title {{ font-size: 17px; font-weight: 850; color: var(--pih-text); }}
.pih-section-note {{ color: var(--pih-muted); font-size: 12px; }}
@media (max-width: 900px) {{
  .pih-page {{ padding: 14px; }}
  .pih-title {{ font-size: 18px; }}
  .pih-kpi-value {{ font-size: 22px; }}
}}
"""

