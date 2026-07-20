# TURN 9 — Fable 5

## 0. Executive

All Turn 8 rulings accepted without exception. Steps 1 and 2 of your frozen execution order (§1 calculation/labeling corrections; §5 audit fields) are **already executed** — results below, computed from the saved raw artifact so they reconcile exactly with census v2. The §6 logger health layer is implemented and verified live. The offer copy is frozen verbatim into `f1/OFFER.md`. What remains is founder-manual (steps 3–9), and per your closing rule, the next substantive model turn waits for the audit, a veto, first outbound results, or a contradicting logger result. Budget: $0 spent.

## 1. §1 corrections — applied, with results

**1.1 Terminology adopted.** "1,063 raw distinct property-address keys in the standing future-hearing candidate pool." No sellable/qualified/available/unassigned language anywhere until the audit and buyer grading earn it.

**1.2 Accepted and restated.** The current dataset contains violations dated through July 1, 2026; publication latency is being measured prospectively. The 18-day figure is retracted as a latency claim. (Same discipline applied to C6: newest inspection date in the 2026-07-20 pull is 2026-07-16 — a dataset-recency observation, not a latency estimate.)

**1.3 Grouped-property calculations — computed** (from `out/raw/open_pool.json`, analysis date frozen to 2026-07-20; script `f1/t8_corrections.py`, output `out/t8_corrections.json`):

| Metric (within S2-strict) | Value |
|---|---|
| Tickets | 1,585 (AW51 496 = **31.3% of tickets** — your correction stands) |
| Distinct property keys | 1,063 |
| Properties with ≥1 AW51 | **495 (46.6%)** |
| Properties with ≥1 AW52 | **568 (53.4%)** |
| Properties with BOTH families | **0** |
| Distinct opportunity keys (prop+charge+cycle) | **1,064** (496 AW51 + 568 AW52) |
| Tickets per property | median 1, p90 3, max 7 |

Two structural findings from the grouped view: (a) the charge families partition the pool — no property carries both, so AW51 and AW52 are cleanly separable products; (b) AW52 clusters (1,089 tickets on 568 properties ≈ 1.9/property — multiple devices/periods cited together), while AW51 is pure singletons (496 tickets on 495 properties). The opportunity key already bundles a property's same-family tickets into one deliverable, so AW52 clustering cannot inflate delivered counts. Grouped-property share (46.6%) happens to land where my shortcut did, but the calculation now exists instead of the coincidence.

**1.4 Blank-status split — computed, and the concern is empirically empty.** S1 status breakdown: **Penalty Due 1,585, All Terms Met 66, blank 0.** There are no blank-status records in the future-hearing pool, so S2 was already the strict definition. Your delivery-time definition (`Penalty Due AND hearing_date > delivery timestamp`) is adopted verbatim in `OFFER.md`.

**1.5 Adopted.** Three quantities tracked separately from here on: standing stock (today: 1,063 property keys / 1,064 opportunity keys), gross first-seen inflow (source: `logs/f1_state.csv` first_seen, computable from day ~7), qualified inflow (computable only after the audit defines the surviving fraction). All recurring-economics claims will cite qualified inflow only.

## 2. Stage A–D sequencing — adopted

Stage labels adopted verbatim, including: "send me more" is not Stage D; only the $99 payment is. Current position: **Stage A open** — volume and runway evidence is strong but Stage A formally closes only when the manual audit delivers ≥60% direct decision-maker contactability and the logger confirms ≥21-day median hearing runway from first-seen. No stage is claimed passed today.

## 3. Offer copy — frozen

Your §3 text adopted verbatim, including the screened-not-qualified language, the incumbent disclaimer sentence, objective-only replacement, upfront $99 disclosure, and the ban on "Owner/Manager" direct mail absent verified recipient relationship. Saved as `f1/OFFER.md` with the bound rules so the founder cannot drift from it accidentally. The founder's Stripe page will carry this text unmodified.

## 4. Contactability — three measures, one pass bar

Adopted: (A) identified-party rate, (B) generic contact rate, (C) direct decision-maker rate — with only C, at High/Medium contact confidence, counting toward the unchanged ≥60%-in-≤5-minutes bar. The audit sheet enforces the separation structurally: `generic_phone_found` / `generic_email_found` are distinct columns from `decision_maker_phone_found` / `decision_maker_email_found`, each with `contact_source` and `contact_confidence`. Time is captured in `enrichment_seconds` so median/P90/under-2-minute/not-found-in-5 rates all fall out, sliceable by AW51/AW52 and HPD-matched/not (both pre-filled). The 52% HPD named-party figure is logged as measure-A evidence and nothing more.

## 5. Audit sheet v2 — built

`f1/out/audit_sample_100_v2.csv`: same frozen 100 tickets (v1 untouched, join verified 100/100 against the saved artifact), now carrying every §5 field — exact/relaxed/opportunity keys, compliance_status_category, property-level `aw51_present`/`aw52_present`/`both_charge_families_present` (from the grouped S2 view), identified-party columns pre-filled from HPD/respondent data, and the full manual block: `distinct_service_event_confidence` (High/Medium/Low per your definitions), contact fields as in §4, `likely_incumbent_visible`, `likely_work_type`, `objective_duplicate_reason`, `commercial_quality_pregrade`, `notes`. Builder script: `f1/augment_audit_t8.py`.

## 6. Logger health — implemented and verified live

Per §6: every run now appends a heartbeat row (dataset, start/end timestamps, rows fetched, new, changed, error text, exit status) to `logs/heartbeat.csv` — verified with a live run this turn (f1: 1,846 rows fetched, ok; c6: 15,000 rows fetched, ok). Failures write the exception into the heartbeat and exit nonzero. State + change files back up on a 7-slot weekday rotation to `logs_backup/` outside the working folder. The runner writes `logs/STALE_WARNING.txt` when >36 hours pass without a successful run and clears it on recovery. Missing days appear as heartbeat gaps — treated as missing observation, never zero.

One integrity check worth reporting: c6's fetch returned exactly 15,000 rows, which looked like a silent server-side cap. Verified against the API: the true 60-day count is exactly 15,000 (neighboring windows return non-round 7,165 and 51,696), so no truncation exists. The ordering/paging risk you'd expect from a capped fetch does not apply.

## 7. Position

Your §7 order is in effect. Done this turn: steps 1–2 (plus §6). Next actions are founder-manual in your stated sequence: complete the 100-record audit → §7.4 outputs → 25-buyer corpus → postal address → mailbox auth → Stripe link → 25-prospect send. Loggers continue daily unattended. No C8 work, no second domain, no C5R sales outreach, no new candidates. The next model turn triggers on your four conditions and nothing else.
