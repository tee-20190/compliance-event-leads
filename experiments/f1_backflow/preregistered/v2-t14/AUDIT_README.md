# How to complete the manual audit — audit_opportunities_100_v3.csv

**Work ONLY in `out/audit_opportunities_100_v3.csv`.** (`audit_sample_100.csv` and `_v2.csv` are frozen artifacts — do not edit.) One row = one property-level opportunity: 50 AW51 + 50 AW52, seed 20260720. Expect ~4–6 hours total. Hard cap: **5 minutes (300 seconds) research per row** — if nothing found by then, record "not found" and move on; that IS the data.

Pre-filled for you: all source facts, ticket aggregation, delivery-filter pre-checks, HPD registration + best contact name (42 rows). Your job is the judgment columns:

| Column | What to enter |
|---|---|
| `aggregate_record_complexity` | Low = one clear ticket/episode (pre-filled where auto-certain — revise if wrong). Medium = several records but one understandable property-level need. High = devices/cycles/respondents/statuses make the commercial story unclear. |
| `deliver_as_one_property_lead` | Y/N — could you honestly sell this row as ONE opportunity? |
| `reason_not_deliverable` | If N: why (duplicate / unclear / resolved / other). |
| `distinct_service_event_confidence` | High / Medium / Low per the same logic at property level. |
| `property_owner_type` | e.g. LLC landlord / HDFC co-op / commercial / institutional / owner-occupied. |
| `generic_phone_found`, `generic_email_found` | Y/N — ANY public number/email for the org/building (front desk counts here). |
| `decision_maker_phone_found`, `decision_maker_email_found` | Y/N — contact tied to owner / managing agent / property manager / officer / facilities-compliance decision-maker. **This is the pass metric.** |
| `contact_source` | Where found: HPD name→search / Google / company site / directory / other. |
| `contact_confidence` | High = explicitly the decision-maker. Medium = right org, role uncertain. Low = generic/weak (Low does NOT count toward the pass bar). Spellings must be exactly `High`/`Medium`/`Low` — typos are rejected, not guessed. |
| `contact_role` | Who the found contact reaches: `owner` / `managing_agent` / `officer` / `property_manager` / `general_office` / `other`. Fill whenever a decision-maker contact = Y. **`general_office` counts as Medium at most, and only when the office clearly belongs to the responsible owner/agent/manager/respondent entity and can plausibly route the enforcement matter — a generic property, tenant, directory, or unrelated company number does NOT qualify just because someone answers** (Turn 14 §1). |
| `enrichment_seconds` | Actual seconds spent (use a timer). **If you hit the cap with nothing found, enter exactly `300`** — not-found rows are costed at 300s in the fulfillment model (Turn 12 §1.2). Found rows: the real number. |
| `likely_incumbent_visible` | Y/N/unknown — any sign an existing tester/plumber is engaged (permits, signage, listing mentions). |
| `likely_work_type` | install / test / filing / unknown. |
| `commercial_quality_pregrade` | A = commercially strong enough for the paid pilot. B = plausible and accurate enough, but likely needs buyer research. C = clearly unsuitable — identifiable defect or noncommercial condition (Turn 14 §5). **C removes the row from the deliverable count AND requires a concrete reason** in `reason_not_deliverable`, `objective_duplicate_reason`, or `notes` — a bare C is treated as incomplete. This measures your screening only, never what a buyer would pay for. |
| `notes` | Anything odd. |
| `objective_duplicate_reason` | Fill ONLY if this row objectively duplicates another opportunity (same underlying property/matter) — say which and why. Populating it excludes the row from the final count (Turn 14 §4). Leave blank / `none` / `not_applicable` otherwise. |

**Rules:** research with public sources only; no paid enrichment; no calls. Do rows in order (they're pre-shuffled). Don't skip hard rows — "not found in 300s" is a valid, needed result.

**Pass bar being tested (GPT Turn 10):** ≥60% of rows with a High- or Medium-confidence decision-maker phone/email within the 5-minute cap, reported separately for AW51 and AW52, then combined with weights AW51 0.466 / AW52 0.534. Also produced from your columns: median + P90 enrichment time, high-complexity rate, incumbent-visible rate, and the % surviving every delivery filter (`passes_all_data_filters` = Y AND your contact result).

**Progress check / final report:** run `python f1\analyze_audit_v3.py` anytime. While incomplete it prints ONLY which columns still need values plus coding-consistency warnings — deliberately no partial pass rates, so interim results can't steer your later rows (Turn 14 §6). Once all 100 rows are coded it writes the full evidence pack to `f1/out/audit_report_v3.md` (Wilson + MOVER CIs, funnel with losses, timing views, verdict, script hash). The analysis is frozen (v2-t14, sha256 ed6a739ca761) — do not edit the script; if something seems wrong, note it and raise it in session. Blank ≠ No: leave a field empty only if you haven't done it yet. `unknown` and `N` are different answers.
