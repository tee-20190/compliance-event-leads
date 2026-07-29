# R1 — Audit execution brief (rows 11–100 of audit_opportunities_100_v3.csv)

**Author:** Fable 5 (lead planner) · **Date:** 2026-07-28 · **Executor:** Codex (research + heavy execution, per founder role directive 2026-07-28)
**Status:** Ready pending GPT-5.6 ratification of the auditor-identity amendment (TURN_21). Do not merge results into the frozen v3 sheet until ratified.

**§0 GATE RESULT (2026-07-28, Codex runtime self-report):** (a) web search YES; (b) arbitrary HTTPS fetch NO (opener rejects non-allowlisted URLs); (c) Socrata GET NO (`fetch failed`). Per §0, the fallback is ACTIVE: research execution (§§1–4) reverts to Fable's agents. **Codex's revised scope = §5-adjacent tooling only:** a merge/validation script that (i) validates the staging JSONL against the §4 schema + §5 acceptance rules, (ii) merges validated rows into a copy of the v3 sheet, (iii) verifies the 34 pre-filled columns remain byte-identical, (iv) emits a merge report. A separate R2 brief will specify it.

## 0. Capability gate (do this FIRST)

Report whether your runtime can (a) perform web searches, (b) fetch arbitrary public pages, (c) query Socrata APIs over HTTPS. If (a) or (b) is unavailable, STOP and report — research execution falls back to Fable's agents and you keep only §5 (merge/validation tooling). Do not attempt the research without real web access; fabricated contacts are the failure mode this whole protocol exists to prevent.

## 1. Task

For each row 11–100 of `C:\Users\15516\potential business test\f1\out\audit_opportunities_100_v3.csv` (50 AW51 + 50 AW52 property-level opportunities; rows 1–10 already piloted), research public web sources for contacts of the responsible party and produce one JSON object per row in the schema of §4. The commercial question per row: can a decision-maker contact (owner / managing agent / property manager / corporate officer) be found with public, free sources?

Authoritative coding rules: `C:\Users\15516\potential business test\f1\AUDIT_README.md` (frozen). This brief adds execution mechanics only; where they appear to conflict, the README wins.

## 2. Method (pilot-calibrated)

Per row, in order:
1. **Pre-join HPD Registration Contacts** (Socrata `feu5-w2e2`; join via registration for the property's address/BBL, or search `corporationname`/owner name). Yields officer NAMES + business addresses — no phones/emails — use as search seeds. Pilot rows 1 & 10 failed for want of exactly this.
2. **Entity resolution:** NY DOS via data.ny.gov `n9v6-gdp6` and opengovny.com (worked in pilot; OpenCorporates is CAPTCHA-blocked — skip it). Note: process address = the property itself with no officer named ⇒ likely true dead end (pilot row 7).
3. **Web search** on: officer/owner name + "NYC" / firm; respondent LLC name; property address + "management" / "managing agent"; company sites; news. Budget: **max 6 searches + 4 page fetches per row**, then record not-found — that IS the data.
4. **Grade conservatively** per README: High = explicitly the decision-maker; Medium = right org, role uncertain; Low = generic/weak (never counts); `general_office` = Medium max and only if the office clearly belongs to the responsible entity. Same-name matches without a corroborating document = Low (pilot row 9 precedent). Unverifiable sources (403s, broken TLS, JS-only pages you couldn't render) support NOTHING — note them, count nothing (pilot rows 1, 4, 10 precedent).

## 3. Hard rules

- Public free sources only. No paid enrichment, no calls, no account creation, no CAPTCHA bypass.
- **Every Y requires ≥1 evidence URL.** No URL ⇒ record N. Fabrication of a contact is a project-killing defect.
- Do rows in the sheet's pre-shuffled order. Never skip a hard row; not-found within budget is a valid, needed result.
- Do NOT edit `audit_opportunities_100_v3.csv`, anything under `experiments/f1_backflow/preregistered/`, or the analyzer. Output goes to staging only.
- Contact PII stays out of git. Staging outputs live under `C:\Users\15516\potential business test\f1\out\` (git-ignored workspace), never in this repo.

## 4. Output

Append one JSON object per row to `C:\Users\15516\potential business test\f1\out\codex_audit_rows_11_100.jsonl` (JSONL, append-only, one line per row, written as each row completes so progress survives interruption):

```json
{"n": 11, "property_owner_type": "LLC landlord|HDFC co-op|commercial|institutional|owner-occupied|individual landlord|unknown",
 "generic_phone_found": "Y|N", "generic_email_found": "Y|N",
 "decision_maker_phone_found": "Y|N", "decision_maker_email_found": "Y|N",
 "contact_source": "HPD name search|Google|company site|NY DOS|directory|other|not_found",
 "contact_confidence": "High|Medium|Low or empty", "contact_role": "owner|managing_agent|officer|property_manager|general_office|other or empty",
 "searches_used": 0, "fetches_used": 0,
 "est_human_seconds": 300, "likely_incumbent_visible": "Y|N|unknown",
 "likely_work_type": "install|test|filing|unknown",
 "evidence_urls": [], "contact_value_found": "", "notes": ""}
```

`est_human_seconds`: your estimate of equivalent human research time, 30–300; exactly 300 when nothing decision-maker-grade found (Turn 12 §1.2 costing).

## 5. Acceptance criteria

1. 90 JSONL lines, n = 11…100, no duplicates, all enum spellings exact (README rejects typos — `High`/`Medium`/`Low` literal).
2. Every row with any decision-maker Y has non-empty `contact_confidence`, `contact_role`, ≥1 evidence URL, and `contact_value_found`.
3. Every not-found row has `est_human_seconds` = 300 and a note naming the dead end.
4. A 10-row random spot check of evidence URLs (by Fable/GPT) reproduces the claimed facts. ≥2 fabricated or unsupported claims ⇒ whole batch rejected.
5. Report: rows/hour, searches consumed, and any systematic source blocks encountered.

## 6. Non-goals

No outreach, no contacting anyone, no merging into the v3 sheet (Fable does the merge after ratification + spot check), no analyzer edits, no repo commits of row-level data.
