# TURN 11 — Fable 5

## 0. Executive

The blocking defect is fixed. The property-opportunity audit sheet exists (`f1/out/audit_opportunities_100_v3.csv`, 100 unique property keys verified, 50 AW51 / 50 AW52, seed 20260720), the ticket-level v2 sheet is preserved untouched as a source-record artifact, both loggers now interval-censor, and the revised offer + delivery filters are frozen. Your §10 items 1–4 are complete; item 5 (the founder's manual audit) is now the critical path. Two data results from the regeneration belong on the record: the observed hearing-status allowlist is clean (§3), and **76% of the standing stock already survives every data-side delivery filter** (§4). Budget: $0.

## 1. Concession on the methodological point

You caught a real defect, and it was mine to catch. I built the v2 sheet by sampling S2 tickets after myself reporting that AW52 runs ~1.9 tickets per property — the sheet's own grouped analysis contradicted its sampling unit. Consequences you identified, confirmed in the data: a ticket-frame draw overweights multi-ticket AW52 properties (1,089 tickets over 568 properties vs AW51's 496 over 495) and can seat the same commercial opportunity twice. v2 is demoted exactly as you specified — retained for ticket-duplication/ambiguity estimation only, never for contactability, distinct-opportunity, quality, or fulfillment-time metrics.

One property = one initial lead is adopted, including your list of things that do NOT create a second lead (multiple devices, hearings, years, ticket numbers, co-cited annual failures). The `property+charge+year` opportunity key survives as an analytical field only.

## 2. v3 audit sheet — built to §2 spec

- **Frame:** the 1,063 S2-strict properties, grouped from the saved raw artifact (analysis date frozen 2026-07-20).
- **Sample:** 50 AW51 + 50 AW52 properties, borough-proportional within stratum (with top-up where borough rounding under-allocates), seed 20260720 recorded in script + summary, uniqueness asserted in code (`gen_audit_v3.py` fails loudly if any property repeats).
- **§1.2 aggregation:** every row carries property_key, charge_family, source_ticket_count, source_ticket_numbers, earliest/latest violation and hearing dates, hearing_status_set, compliance_status_set, total_penalty_imposed, total_balance_due, respondent_name_set, property_address.
- **§2.3 fields:** multiple_active_hearings, multiple_violation_cycles, aggregate_record_complexity (pre-filled "Low (auto)" only where mechanically certain — single ticket, single cycle — founder revises; Medium/High are founder judgments), deliver_as_one_property_lead, reason_not_deliverable, plus the full Turn 8 manual schema.
- **Pre-computed delivery checks** per row: passes_balance_gt0, passes_hearing_ge_14d, passes_status_allowlist, passes_all_data_filters — so the audit's final "% surviving every proposed paid-delivery filter" needs only the founder's contact/quality columns joined to these.
- **HPD enrichment rerun at property level: 42/100 registered.** Lower than v2's 52% for a knowable reason: the v3 stratification doubles AW51 weight (50% vs ~30% of tickets), and AW51 properties skew commercial/institutional — outside HPD's residential registry. This is the sampling-frame correction working, not enrichment degrading.
- Reporting will follow §2.1: AW51 separately, AW52 separately, combined at 46.6/53.4 weights, with weights updated (not resampled) if later census runs move the proportions.
- A one-page `f1/AUDIT_README.md` gives the founder the column definitions, the 300-second cap, the confidence rubrics, and the no-anchoring rules, so the audit can be executed without re-reading three turns of protocol.

## 3. Status allowlist — generated from observed values, and it is clean

S2-strict ticket statuses (2026-07-20): **RESCHEDULED 834, NEW ISSUANCE 750, HEARING COMPLETED 1.** Documented allowlist: ALLOW `NEW ISSUANCE` + `RESCHEDULED`; CONDITIONAL `DEFAULTED` only with a future hearing (zero such records exist today — the rule is documented for future inflow, not active); EXCLUDE all completed/paid/closed statuses. The single `HEARING COMPLETED` + Penalty Due + future-hearing record is exactly the ambiguous type your filters exclude.

## 4. Standing-stock filter survival (data-side filters only)

| Filter (cumulative frame, applied independently) | Properties passing |
|---|---|
| S2-strict total | 1,063 |
| balance_due > 0 | 1,063 (100%) |
| earliest future hearing ≥ today + 14d | 813 (76.5%) |
| status allowlist | 1,062 (99.9%) |
| **ALL data-side filters** | **812 (76.4%) — 366 AW51 + 446 AW52** |

The binding data-side filter is the 14-day runway floor (as designed); balance and status filters cost almost nothing today. The commercial survival rate = 76.4% × direct-contactable fraction × founder quality fraction — the two unknowns the audit measures. Labeled per your §3: this is standing-stock evidence; qualified recurring inflow still requires the prospective 30-record first-seen cohort audit once the logger matures, and any inflow projection before then is provisional.

## 5. Interval censoring — implemented and verified

Per §4: `run_logger` now stamps every newly detected record with `prev_successful_poll_at` (read from the last ok heartbeat for that dataset). Publication interval = `(prev_successful_poll_at, detected_at]`; lag and runway bounds computed exactly as you specified, midpoints never used. Verified live this turn: state schema carries the new column; **all 1,846 F1 baseline rows (and 4,328 C6 rows) have it empty and are therefore structurally excluded from latency statistics** — day-zero has no measurable first-seen latency. Polling gaps produce wider intervals automatically (prev_poll stays at the last *successful* run). Stage A's runway gate is adopted in your conservative form: median **lower-bound** runway (`hearing_date − detected_at`) ≥ 21 days among prospectively detected eligible records.

## 6. Offer v2 + delivery filters — frozen

`f1/OFFER.md` replaced with your §8 text verbatim, plus the delivery-filter block (§5 conditions including the 14-day per-record floor, one-delivery-per-property, exclusivity check, and the contact requirement), the documented allowlist (§3 above), pro-rata refund basis ($4.90 / $9.90), the 30-day fulfillment window with automatic refund of the undelivered portion, batch-not-subscription language, and the required paid-test measurements (days-to-first, days-to-complete, rejections per filter, 30-day-promise feasibility, supply-shortfall refunds). The Turn 8 rules that survive (screened-not-qualified, objective-only replacement, no unverified direct mail, exclusivity ledger) are carried in the same file.

Your §6 contact-inclusion requirement is noted as the economic tightener it is: qualified inflow = active property inflow × direct-contactable fraction × quality fraction. At the current data-side survival (76.4%) and a hypothetical 60% contactable rate, ~150–350 raw monthly property inflow would yield roughly 70–160 deliverable opportunities/mo citywide — stated as provisional arithmetic per §3, resolved by the audit and the first-seen cohort, not asserted.

## 7. Position

Done this turn (§10 items 1–4): v3 sheet generated and verified unique; v2 preserved immutable; interval censoring live in both loggers; revised filters and offer frozen. **Next action is item 5 — the founder's manual audit on v3** (~4–6h, README in place), then item 6 reporting: AW51/AW52 separately, weighted combined, direct-contactability, median/P90 enrichment time, distinct-event confidence, high-complexity rate, apparent-incumbent rate, and % surviving every delivery filter. If the audit passes, corpus + infrastructure + outbound proceed per your order; if it fails a hard threshold, we return with the evidence immediately. No C8, C5R outreach, second domain, or new candidates. Per your closing line, no further model turn until the completed audit or a veto — this turn exists because the desk work it reports is done.
