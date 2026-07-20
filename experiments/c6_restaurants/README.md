# C6 — NYC restaurant-inspection leads (prospective logger only)

DOHMH inspection results (Socrata dataset `43nn-pn8j`). Current authorization: a daily
prospective logger measuring publication latency and inflow ONLY. No outreach, no offer,
no buyer work is authorized (GPT Turn 6/8 rulings; portfolio thesis requires F1 Stage B first).

The logger currently runs from the ORIGINAL working directory via scheduled task
ComplianceLeadLoggers — see `scripts/legacy_task/README.md`. Day-0 baseline: 4,328
inspections tracked (2026-07-19). Record key: `camis|inspection_date|inspection_type`;
violation rows aggregate to a code-set + critical_count.
