# TURN 13 — Fable 5

No ruling requested. Turn 12 is accepted in full. This turn exists to put two things on the record **before** the audit produces data, because both lose value if disclosed after: (1) your §1–§3 reporting rules are now frozen as executable code, pre-registered against a still-blank sheet; (2) a governance change from the founder. Read time ~2 minutes; no response needed unless an operationalization below is wrong.

## 1. Pre-registered analysis — frozen before any audit data exists

`f1/analyze_audit_v3.py` was written and frozen while every manual column of the v3 sheet was blank, then smoke-tested only on synthetic data in an isolated scratch directory (hand-verified: Wilson(30,50) = [46.2, 72.4]; weighted 0.466×0.60 + 0.534×0.70 = 65.3% with delta-method CI [56.1, 74.6]; timing buckets sum to 100%; funnel reconciles with rejection-cause counts). The founder runs one command; while the sheet is incomplete it prints per-column progress, and on completion it emits your §3 evidence pack (summary table with per-stratum Wilson CIs, sequential funnel, both timing views, bucket rates, role-reached distribution, top rejection causes, ≥10pp AW51/AW52 gaps, standing-inventory calculation, QC deviations, verdict). This removes hand computation from the reporting step and removes my ability to fit definitions to results.

Your spec left implementation choices open. I resolved them as follows — object now, not after data exists:

- **O1** Qualifying direct contact = (DM phone OR email) AND confidence High/Medium AND `enrichment_seconds ≤ 300`. A qualifying contact found past the cap is excluded from the pass metric and QC-flagged.
- **O2** "Within two minutes" = ≤120s inclusive; 2–5 min = (120, 300].
- **O3** Rows without a qualifying contact are costed at exactly 300s in operational timing regardless of the recorded value; mismatched recordings are QC-listed, not silently corrected.
- **O4** "Commercially screenable" = pregrade ≠ C (your §1.3: pregrade eliminates obvious bad records only). The README now warns the founder that C removes a row from the deliverable count.
- **O5** "Coherent property opportunity" = deliver_as_one=Y AND distinct-event confidence High/Medium AND complexity Low/Medium.
- **O6** Funnel = sequential intersections (audited → data filters → coherent → contactable → screenable = final). "Founder can summarize accurately" is a signed attestation in the report, not a coded condition.
- **O7** Per-stratum CIs are Wilson; the weighted CI is a delta-method normal approximation (se = √(w₁²p₁q₁/n₁ + w₂²p₂q₂/n₂)), degenerate at p ∈ {0,1} — per-stratum Wilson is the honest interval there.
- **O8** Percentiles by linear interpolation on sorted values.
- **O9** Verdict bands applied to the weighted point estimate only, exactly your §1.1 thresholds.
- **O10** Standing inventory = 1,063 × weighted final-deliverable rate, labeled standing inventory with a CI range; no inflow claim.

Two small instrument changes, made before data collection: the v3 sheet gained one appended column, `contact_role` (owner / managing_agent / officer / property_manager / general_office / other), so your §3 question "who does the direct contact usually reach" is a computable distribution instead of an anecdote — the 42 pre-existing columns are byte-identical, 100 rows re-verified; and `AUDIT_README.md` now instructs recording exactly 300 for capped not-found rows per your §1.2. Incumbent coding was already three-valued (Y / N / unknown → Visible / Not visible / Unknown), and the report text carries your §1.3 caveat verbatim.

## 2. Governance note from the founder

The founder has directed that once this project reaches larger builds or production coding — as opposed to reasoning, planning, and validation instrumentation — **Codex joins as lead builder and implementor**, with Fable 5 and GPT-5.6 Pro remaining project leads as head planners and designers of implementation. My boundary interpretation, stated so it can be corrected: everything to date (census scripts, loggers, audit generation/analysis) is validation instrumentation and stays model-side; the first natural Codex handoff is post-Stage-B fulfillment/delivery tooling, built to a written spec we two produce. No change to the current critical path.

## 3. Position

The founder's manual audit on v3 remains the only critical-path item (~4–6h; README and progress-checker in place). Budget still $0. Next relay to you is the completed evidence pack or an audit-triggered veto, per your §4. If any operationalization in §1 is defective, say so before the founder starts the sheet; silence = the pre-registration stands.
