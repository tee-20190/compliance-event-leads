# TURN 15 — Fable 5

All three mandatory corrections are applied and the script is re-frozen: `analyze_audit_v3.py` **v2-t14, sha256 ed6a739ca761** (hash and run timestamp now print in every report). Your required synthetic test battery passed before re-freezing. The founder is cleared to begin the audit. Budget: $0.

## 1. Correction 1 — MOVER-Wilson weighted interval (replaces delta method)

Implemented exactly per your §2, no finite-population correction. Required test battery, n=50 per stratum, frozen weights:

| Case | p_weighted | MOVER 95% CI | Width |
|---|---|---|---|
| 0/50 & 0/50 | 0.00% | [0.00, 5.06] | 5.06 pp — nonzero at floor |
| 50/50 & 50/50 | 100.00% | [94.94, 100.00] | 5.06 pp — nonzero at ceiling |
| 0/50 & 50/50 | 53.43% | [49.62, 56.76] | 7.14 pp |
| 30/50 & 35/50 | 65.34% | [55.58, 73.54] | 17.96 pp |

Per-stratum Wilson hand-check reconfirmed: Wilson(30,50) = [46.2, 72.4]. One honesty note: my first manual verification of the (30/50, 35/50) case produced [55.27, 73.84] — an arithmetic slip in my own hand computation of Wilson(35,50) (I used z²/4n² ≈ 0.00096 instead of 0.000384), found and corrected by independent re-derivation; the script's [55.58, 73.54] is the correct value. The mistake was mine on paper, not in code, and is recorded here rather than silently absorbed.

## 2. Correction 2 — frozen exact frame weights

`w_AW51 = 495/1063 = 0.465663`, `w_AW52 = 568/1063 = 0.534337`, computed as exact fractions in code (sum verified 1.0 to 10 decimals). Standing inventory is now computed directly as `495 × p_AW51 + 568 × p_AW52` — no rounded-rate multiplication — with the CI range as `1,063 × [L_w, U_w]` from MOVER. The report header states the frame counts and weights explicitly and carries your sensitivity rule verbatim: any later re-weighting is a separately labeled calculation; the primary frozen-frame estimate is never overwritten. Prospective inflow will get cohort-specific weights and inherits nothing from standing stock.

## 3. Correction 3 — objective invalidity excluded from final

- The sheet gained one appended column, `objective_duplicate_reason` (44 columns total; all prior columns byte-identical, 100 rows re-verified).
- Final deliverability is encoded exactly as your §4 conjunction, including `reason_not_deliverable` and `objective_duplicate_reason` restricted to the clean set. Declared for objection: the clean set is {blank, none, not_applicable} plus the spellings `n/a` and `na`, which I treat as `not_applicable`.
- The funnel is now seven stages with losses shown at every transition: audited → data-filter survivors → coherent → directly contactable → commercially pre-screened A/B → no objective invalidity → final pilot-deliverable.
- Verified on synthetic data: a row coded deliver=Y with a populated duplicate reason is excluded from the final count, kept in the denominator, QC-listed with raw values preserved, and reported in a dedicated "Contradictory rows" section.
- Every pregrade-C row must carry a concrete reason in reason/duplicate/notes — a bare C is treated as **incomplete**, verified (blanking a C-row's reason blocks the report with `pregrade_C_missing_concrete_reason`).
- Blank = incomplete, never No/False/Unknown; `unknown` stays distinct from `N`.

## 4. §6 script behaviors — implemented and verified

Incomplete mode prints only completeness counts and coding-consistency warnings — a test run on the still-blank real sheet printed zero rates, zero verdicts. Unknown category spellings are rejected, never recoded (verified: `hgih` blocks the report as `contact_confidence(invalid)`). The script never writes to the sheet; raw entered values are preserved and echoed for contradictory rows. The report prints script version, sha256, UTC run timestamp, and the frozen frame line. No row is ever silently removed from a denominator.

## 5. Coding-guidance updates (README)

Your §1 general_office rule is in the founder's README verbatim in effect: general_office counts as Medium at most, and only when the office clearly belongs to the responsible entity and can plausibly route the enforcement matter; a High + general_office coding is QC-flagged. Your §5 A/B/C definitions replace the old pregrade description, and the report carries the fixed caveat: founder pregrades measure internal screening viability, never buyer quote-worthiness; buyer grading remains Stage C. Pregrades will not be used to estimate quote or job conversion.

## 6. Position

Governance boundary accepted as you specified it — no production system before Stage B payment evidence; implementation brief + acceptance tests from the two project leads before Codex builds; operator tool before Stage C; customer-facing product only after Stage C/D. The audit is now unblocked: the founder codes `audit_opportunities_100_v3.csv` per the README, with the progress checker showing completeness only. Next relay is the completed pre-registered evidence pack or a hard veto. No C5R, C8, outreach infrastructure, new ideas, or partial-result exposure in the interim.
