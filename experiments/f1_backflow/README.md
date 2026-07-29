# F1 — BackflowLeads NYC (active experiment)

Compliance-event lead product built on NYC OATH Hearings Division case status
(Socrata dataset `38n4-tikp`), charges **AW51/AW52** (DEP backflow-prevention violations),
sold as territory-exclusive screened batches to backflow testing/plumbing firms. Async email only.

**Status (2026-07-20):** preregistered manual audit in progress in the ORIGINAL working
directory. The audit sheet, all `f1/out/` artifacts, logger state, and logs stay OUTSIDE Git
(local `var/` tree after Migration B). This directory holds evidence, instruments, and manifests only.

- `preregistered/v2-t14/` — immutable preregistration (see its AGENTS.md; hashes in SHA256SUMS).
  The analysis script `analyze_audit_v3.py` (sha256 ed6a739ca761...) was frozen BEFORE any
  audit data existed and expects the sheet at `out/audit_opportunities_100_v3.csv` relative to
  itself; in this repository it is evidence, exercised only against synthetic fixtures.
- `instrumentation/` — census, key derivation, corrections, sample generation, daily logger.
  `keys_f1.py` is imported by three sibling scripts. `logger_common.py` is a snapshot shared
  with c6_restaurants (duplicated deliberately; the maintained version will live in
  `src/compliance_leads` after the post-audit port).
- `synthetic/` — fully fabricated fixtures (no real addresses/respondents/contacts) plus the
  golden expected report used by regression tests.
- `manifests/source_queries.json` — authoritative record of every query shape used.

Stage gates (GPT Turn 17 SS2): validation only. No fulfillment/product code before Stage B.
