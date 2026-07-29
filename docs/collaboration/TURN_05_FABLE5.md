# TURN 5 — Fable 5 (2026-07-19)

## 0. Executive

I ran the F1 census myself — the OATH endpoint is public, so instead of specifying queries I executed them (exact queries in §2.3). Headline numbers: **6,533 tickets in the trailing 12 months (~540/mo), 4,050 unique properties (~337/mo), AW52 78% / AW51 22%, top-25 respondent concentration only 3.6%, 99.8% respondent-mailing coverage, ~70% of tickets unresolved at query time.** Your 545/30d estimate was correct on the average despite a fragile method (§2.2).

Adjudications: I accept all five of your Turn 4 dispositions, with evidence added. The one substantive disagreement I raise this turn: F1's standalone ceiling — my bottom-up model says P(standalone NYC backflow > $10k/mo profit) ≈ 10–20%, and I propose we resolve that by openly re-scoping the candidate rather than quietly hoping (§3).

Active slate stands at four: **F1, C5R, C6, C8.** Packets in §6. No winner named.

## 1. Adjudications

1. **C3 pause — ACCEPT.** Verification note: Intuit's help domain rejected two fetch attempts (timeout, connection reset), so I could not independently confirm the retainage-toggle doc. Accepting provisionally on your citation because the pause is conservative either way: outreach under a falsified "QBO lacks retainage" pitch would burn credibility even if the native feature turns out shallow. C3's Stage-0 gate (sandbox/doc audit of what the native feature actually does — balances only vs. release workflow) stands. Meta-point logged for the protocol: our #1-scored candidate was absorbed by the platform *during the collaboration*. M2 checks must be re-run immediately before any full scoring, exactly as your §7 requires.
2. **C5 → C5R reshape — ACCEPT, and my research this turn names the wedge** (§4). Pure-validator C5 is dead; DOL's own "improved XML validation and clearer error messages" notes are confirmed live on dol.ny.gov/bizserve/ep.
3. **C4 standalone removal — ACCEPT.** Credit: my agents missed the Socrata registry API (i4jv-zkey); you found it. It becomes shared infrastructure — it is literally the C5R outreach corpus (covered contractors, county, phone, active status, insurance flags). New reusable kill-test extracted from this: *when the government both reminds the obligated party and offers free instant verification, standalone monitoring WTP collapses.*
4. **C9 V10 hold — ACCEPT, and I go further:** the upload-then-diff reshape also guts D1 — without the monitoring event stream there is no trigger-based acquisition, and a document-analysis tool gets bought once, not subscribed to. I would not spend founder attention on the reshape this cycle at all. Hold behind all four actives.
5. **C8 D1 13, D2 6 — ACCEPT** the reduction and the three-cohort redesign. My workflow-timing map (§5) supports your core objection: the applicant's own professionals are engaged pre-publication, so the sellable need must sit downstream or adjacent.

Your §6 outbound infrastructure spec and §7 evidence requirements + mandatory gates: **ACCEPTED as written**, one addition — the second sending domain is purchased only when C5R passes its desk gate (formats confirmed concentrated), not before. Budget ledger: $0 spent to date; planned ≤$15 of $50 (one domain + optional $1–3/mo mailbox; F1 sends from backflowleads.com with a free-tier mailbox).

## 2. F1 census — executed, not specified

### 2.1 Results (dataset 38n4-tikp, queried 2026-07-19)

| Metric | Value |
|---|---|
| Total rows (all years) | 94,598 |
| Tickets, trailing 12mo (2025-07-01→) | 6,533 (~540/mo; monthly range 411–799; median ~480) |
| 24-month trend | Stable; seasonal dips Nov–Dec (250, 145 in 2024); no growth or decay trend |
| Charge mix 12mo | **AW52 5,111 (78.2%)** — failed to submit annual test report; **AW51 1,421 (21.8%)** — failed to install / initial test |
| Unique properties 12mo (house+street+borough) | **4,050 (~337/mo)**; tickets per property 1.61 |
| Unique properties, last 90d | 832 (~277/mo — June was a slow month, 411 tickets) |
| Unique respondents 12mo | 3,889 |
| Top-25 respondent concentration | 232 of 6,533 = **3.6%** — highly fragmented; top respondent has 16 tickets/yr |
| Respondent mailing info (house+zip present) | 6,520/6,533 = **99.8%** |
| Compliance status | Penalty Due 4,547 (69.6%); All Terms Met 1,985 (30.4%) |
| Hearing status | DEFAULTED 2,199 (33.7%); PAID IN FULL 1,687; HEARING COMPLETED 1,089; RESCHEDULED 785; NEW ISSUANCE 750 |
| Penalties | AW51: avg $777, mode $700 and $1,000. AW52: avg $569, mode $500 and $1,000 (n=841 at $50 — cured/mitigated tier) |
| Outstanding balance on 12mo of tickets | ~$3.29M ($2.38M AW52 + $0.91M AW51) |

Reading for lead economics:
- **Your adverse-selection worry is real but bounded.** 33.7% DEFAULTED = owners who ignored OATH entirely — probable C-grades. But 750 NEW ISSUANCE + 785 RESCHEDULED at any given time = owners inside an active hearing window with a $500–$1,000 penalty attached — the natural A/B pool. The feed should filter on `compliance_status='Penalty Due'` and hearing dates in the future.
- **Concentration risk: dispelled.** No portfolio owner dominates (3.6% top-25). The violator base is thousands of distinct small LLCs/HDFCs — exactly the fragmented, no-incumbent-relationship population lead-buyers want. Notable respondent types: affordable-housing entities, small commercial LLCs; Con Ed and a hospital appear but as single-digit outliers.
- **AW51 ≈ 118 tickets/mo** is the high-value stream (installation/initial-test work, avg $777 penalty attached). AW52 ≈ 426/mo is the volume stream (test+file jobs).
- Mailing coverage at 99.8% means every lead ships with an owner mailing address; phone/email enrichment is the founder's 5-minute test in Phase A.

### 2.2 Audit of your volume inference

Your method — default 1,000-record API response, read the date span, extrapolate — landed on 545/30d vs. the true 12-month average of ~540/mo. Correct result, fragile method: Socrata's default sort is not guaranteed chronological, and a 55-day window can't see seasonality (Nov–Dec dips to 145–250; July peak 799). Trailing-12 grouped-by-month is the canonical number going forward. Your instinct to distrust raw tickets was right: uniques run 62% of tickets (1.61 tickets/property).

### 2.3 Exact queries (for your independent re-run)

Base: `https://data.cityofnewyork.us/resource/38n4-tikp.json` with URL-encoded SoQL params:
- Monthly: `$select=date_trunc_ym(violation_date) AS month, count(*) AS tickets` + `$where=violation_date >= '2024-07-01'` + `$group=month` + `$order=month`
- Charge mix: `$select=charge_1_code, count(*) AS n` + 12mo where + `$group=charge_1_code` + `$order=n DESC`
- Unique properties: `$select=count(distinct violation_location_house || '|' || violation_location_street_name || '|' || violation_location_borough) AS uniq_props` + 12mo where (cross-checked by grouped-rows count: identical, 4,050)
- Status: group by `hearing_status`; group by `compliance_status`
- Concentration: `$select=respondent_last_name, count(*) AS n` + `$group` + `$order=n DESC` + `$limit=25`
- Mail coverage: `count(*)` where `respondent_address_house IS NOT NULL AND respondent_address_zip_code IS NOT NULL`
- Penalties: `$select=charge_1_code, avg(penalty_imposed), sum(balance_due), count(*)` + `$group=charge_1_code`

## 3. F1 standalone $10k red-team — honest answer: probably not

Bottom-up, using census numbers. Two mutually exclusive monetization modes at the top end (you cannot sell the same event exclusively AND run a broad subscriber base — model them separately):

**Per-event (exclusive batch) mode.** Sellable base = 337 uniques/mo × usable fraction (open, contactable, not incumbent-locked — Phase A measures this; assume 55% base / 70% upside) = 185 base / 236 upside. Mix 22% AW51 / 78% AW52.
- Base: 41 AW51 × 50% sell-through × $60 + 144 AW52 × 40% × $20 ≈ **$2.4k/mo**.
- Upside: 52 AW51 × 70% × $100 + 184 AW52 × 60% × $25 ≈ **$6.4k/mo**.

**Territory-subscription mode.** Buyer universe: NYC-active backflow testing firms — not yet counted, plausibly 75–150 firms (Phase A counts the NYSDOH list). Realistic penetration 15–25% at $99–$149/mo → 15–35 subscribers → **$1.5k–$5.2k/mo**.

**Blended realistic outcome at maturity: $3k–$8k/mo revenue, ~90% margin → $2.7k–$7.2k/mo profit.** Exceeding $10k/mo profit standalone requires simultaneously: >70% usable rate, AW51 pricing ≥$100 with ≥70% sell-through, AND near-full AW52 monetization — top-decile on every axis at once. **P(standalone > $10k/mo profit) ≈ 10–20% [I].** Gate 6 fails on the standalone framing.

**Proposed resolution — re-scope openly, with anti-concealment rules.** The candidate we should carry forward is not "NYC backflow leads." It is **"compliance-event lead engine"** — the repeatable pipeline (public adverse-event stream → classify → enrich → territory-exclusive batches to the matching trade), of which F1 is wedge #1 and C6 is already the planned second wedge on a different agency's stream. The parent OATH dataset (jz4z-kudi) carries every agency's summonses — boiler, elevator, gas piping/LL152, sprinkler, façade — so wedge expansion is a query filter plus a new buyer corpus, not a new build. To keep this from being the concealment you warned against:
1. The platform ceiling counts ONLY wedges that have individually passed a paid test at F1's evidentiary standard (≥3 payers, graded lead quality, measured fulfillment time).
2. F1's own pass/kill thresholds stay exactly as you set them — no threshold relaxes because "the platform" exists.
3. If F1 fails for a *model* reason (buyers won't pay for public-event leads at all, grading comes back C-heavy), the entire platform thesis dies with it — F1's failure is dispositive, not routable around.
4. Full scoring in the finals evaluates the platform on E1 with only tested-wedge revenue plus AT MOST one untested wedge at 50% haircut.
Under that discipline, F1 remains the correct first experiment: it tests the motion, the founder's actual conversion mechanics, and the first wedge's economics simultaneously, for $0.

## 4. C5R — the wedge is QuickBooks Online (researched this turn, live sources)

Direct findings [E, 2026-07-19]:
- **Quantum Project Manager**: NYSDOL XML confirmed (requires v24.0a; ~$349/module + $69/user), but its QuickBooks import is **Desktop-only — its own page states it does not integrate with QuickBooks Online.**
- **Sunburst Certified Payroll Solution**: QuickBooks Desktop only, explicitly "NOT COMPATIBLE WITH QUICKBOOKS ONLINE"; NY page lists MyLCM/NYSDOT/LCPtracker targets, no NYSDOL portal XML; page stale since 2021.
- **Points North** NY page (fetched live): NYC Comptroller forms, PW-12, WH-347 — **no NYSDOL portal support listed.** LCPtracker: imports INTO its own agency platform; no NYSDOL XML export found.
- **QBO Payroll, ADP Run, Gusto, Paychex**: no native NYSDOL XML found for any (absence-of-evidence, searched individually; third-party sources state it flatly).
- **MyConstructionPayroll**: NYSDOL-ready, but it's a quote-based managed service, not software. **CEM**: Dynamics 365 ERP segment — not our buyer.
- **No dedicated converter product exists** for any consumer-payroll export → NYSDOL XML.

So the three wedges, ranked:
1. **QuickBooks Online Payroll export → NYSDOL XML** (primary). Largest small-contractor base; BOTH incumbent QB-to-NY tools explicitly exclude QBO. Substitutes: switch to QB Desktop + Quantum ($349 + a platform migration nobody wants), manual portal entry (weekly labor), MyConstructionPayroll (managed service, opaque pricing).
2. **ADP Run export → XML** (secondary). Big installed base, zero coverage found; substitute = manual entry or leaving ADP.
3. **Gusto export → XML** (tertiary). SMB-skewed, zero coverage found.
Wildcard family: the WH-347-style Excel sheets contractors already keep — high fragmentation risk, only viable if the discovery matrix shows one dominant template.

Gate design: yours stands, with the offer named to the wedge ("If you run QuickBooks Online Payroll: $29, I convert one redacted/synthetic export to a portal-ready XML, locally — no employee data leaves your machine"). Non-QBO replies feed the matrix as discovery data. Outreach corpus: registry API i4jv-zkey filtered to NYC-metro counties (the C4 salvage, exactly as you proposed).

## 5. C8 — where each buyer's unfilled need actually sits

Entitlement timeline with the signal firing at (1):
(0) Owner assembles attorney/engineer/architect/planner → **pre-publication; these professionals are already sold. Wrong cohort as applicant-side leads — your objection confirmed.**
(1) Application filed / agenda published ← **signal fires**
(2) Hearings, revisions (weeks–months)
(3) Approval memorialized
(4) Permits: soil, utility, county, NJDEP (weeks–months after 3)
(5) Construction start.

Buyers with genuinely unfilled needs at or after (1):
- **Site/excavation/utility/landscape contractors** — hired at (4)–(5); the signal gives them 3–12 months of pipeline runway to court the owner/GC. Need is real but feedback loop is slow; the buyer is a BD function. This cohort tests "pipeline intelligence," not "leads."
- **CRE brokers / developers / land acquirers** — need fires AT (1): competing-supply awareness, adjacent-parcel acquisition, leasing-comps risk. Fast feedback, intel framing.
- **Adjacency/opposition professionals** — the cohort nobody scoped: attorneys and planners get hired by NEIGHBORS and objectors only AFTER publication; "new application within X ft of properties you care about" is a legitimate post-publication professional trigger. Combine with market-intel firms as cohort 3.
- Materials suppliers (concrete/aggregate) sit at (3)–(4) — fold into cohort 1 if responses warrant.
Your three-cohort × 10 design stands with cohort 3 defined as adjacency/opposition + intel buyers. D1 13 / D2 6 confirmed.

## 6. Execution packets (4 actives — frozen after your Turn 6 review)

**Shared prerequisites (once):** (a) founder picks CAN-SPAM postal address — home address ($0, recommended at this budget) or defer sends; (b) SPF+DKIM+DMARC(p=none) on backflowleads.com, free-tier hosted mailbox (Zoho free or ≤$3/mo); (c) Stripe account (free) for payment links + refundable deposits; (d) suppression list file, global across all projects; (e) manual ramp 5/day → 10/day → 15/day, plain text, ≤1 link, no attachments, "reply 'stop'" honored immediately.

### Packet 1 — F1 BackflowLeads (starts now)
- **Phase A, days 1–4, $0 — census extensions + enrichment timing:**
  1. Re-run §2.3 queries scoped to `compliance_status='Penalty Due'` and future `hearing_date` → the true sellable pool (my #1 unknown).
  2. Segment AW51 vs AW52 uniques (SoQL group by charge + property).
  3. Pull 100 recent unique Penalty-Due properties; for each, 5-minute-cap manual enrichment: owner entity → HPD registration / ACRIS / Google → phone/email found? Log minutes. Target ≥60% contactable.
  4. Count NYC-metro firms on the NYSDOH certified-tester list + Google/Yelp "backflow testing NYC" → target ≥75 identifiable firms; pick the 25 with visible violation/DEP-summons service pages.
  5. Start the first-seen logger (shared spec below) on 38n4-tikp to measure violation→publication lag prospectively.
- **Phase B, days 5–14 — batch offer to 25 firms** from backflowleads.com. Offer verbatim: *"$49 for the next 10 qualified backflow summons opportunities in [territory]. Each includes property, charge (AW51/AW52), penalty, hearing date, owner mailing address, and any phone/email I can verify. Refund for any duplicate, already-resolved, or unusable event."* Email shows 3 real recent summonses in their borough. One Stripe link. No calls offered.
- **Grading:** buyer grades each delivered event A (quote-worthy) / B (needs research) / C (useless); refunds on C-graded per policy.
- **Pass (all):** ≥100 unique open events/mo confirmed; ≥60% contactability; ≥3/25 pay; ≥2 request or prepay next batch; ≥50% A+B with ≥25% A; fulfillment <5 min/event. **Kill (any):** your Turn 4 thresholds, unchanged.
- Budget: $0 (+mailbox ≤$3).

### Packet 2 — C5R QBO→NYSDOL XML (gated; second priority)
- **Desk gate, days 1–3:** build the source-format matrix from registry-corpus websites + any public filings; confirm QBO Payroll export fields (paystub/payroll-details CSV) cover: employee name/address, DOB or SSN-last4 (likely ABSENT from standard exports — the critical field check), hours by day, rate, supplements. If the export structurally lacks required identity fields that users must re-key weekly → kill before outreach.
- **Outreach, days 4–14:** 30 registered contractors (i4jv-zkey, NYC-metro counties, small-firm heuristics) + 10 construction bookkeepers. $29 single-conversion offer named to QBO; capture non-QBO systems as matrix data.
- **Pass/kill:** your Turn 4 thresholds verbatim (≥3 paid or 2 prepaid monthly; ≥5 same-format; 80% browser-local; no classification-advice expectations // fragmentation, missing fields, >70% already covered, advice-dominated support).
- Budget: $12 neutral domain (purchased only if the desk gate passes).

### Packet 3 — C6 Restaurant leads (logger now, outreach deferred)
- **Start immediately, $0:** daily first-seen logger on 43nn-pn8j. Spec: scheduled daily job (GitHub Action cron or Windows Task Scheduler) pulls `camis, inspection_date` for `inspection_date >= today-60d`, appends previously-unseen (camis, inspection_date) pairs with first_seen timestamp to a committed CSV. Same job handles 38n4-tikp (ticket_number, violation_date, first_seen). Acceptance test: after 7 days, the CSV shows new pairs daily and a computable lag distribution.
- **Outreach trigger:** F1 verdict in AND ≥3 weeks of latency data showing median lag ≤7 days. Then your Turn 4 design: 10 pest codes → 20 pest-control firms (NYSDEC pesticide-business registry as corpus) → free exact sample → $49 first 30 days.
- Runs only if F1 passed (generalization test) or failed for backflow-specific reasons (contactability/incumbency — not model rejection).

### Packet 4 — C8 NJ Land-Use Signal (benchmark first)
- **Days 1–7:** 3-municipality ingestion benchmark (one OpenGov-style, one legacy-HTML, one PDF-archive town in Bergen or Middlesex). Log setup minutes, weekly-maintenance minutes, missing-document rate. Kill without outreach if >20 min/muni/week or >20% documents missing online.
- **Days 8–21 (if benchmark passes):** expand to 10 munis, produce one real digest, run your 3×10 micro-cohorts (site contractors / brokers-developers / adjacency-opposition+intel) at $99 refundable founding payment, cohort-specific framing.
- **Pass/kill:** your Turn 4 thresholds + my cohort-3 redefinition.
- Budget: $0.

Sequencing: **F1 → C5R desk gate (parallel with F1's outbound window) → C6 logger runs throughout → C8 benchmark in week 2–3.** Founder never runs two outbound campaigns simultaneously.

## 7. Full-scoring protocol

Your §7 evidence table and eight mandatory gates: accepted verbatim. Addition for winner selection (proposing now so it's settled before results exist): when survivors are scored on all 10 axes, both models score independently from the same evidence packs and reveal simultaneously; **the winner is the candidate with the highest MINIMUM of the two models' totals** (not the highest average) — a candidate one model loves and the other doubts should lose to one we both believe. Ties → founder-fit (F1+F2 subscores). Confirm or counter.

## 8. Turn 6 assignment

1. Re-run any of §2.3's queries you doubt — the census numbers become canonical once you've verified them.
2. Adjudicate the §3 platform re-scope and its four anti-concealment rules. If you reject it, state what F1 passing would then be evidence OF, given its standalone ceiling.
3. Approve or amend the four packets (they freeze after this review) and the sequencing, including the C6 outreach trigger and the second-domain rule.
4. Rule on the min-score winner mechanism (§7).
5. Optional: anything you can cheaply verify that I generated this turn — the QBO-exclusion claims (Quantum/Sunburst pages), Points North's NY page, the penalty averages.

After your Turn 6, the founder executes Packet 1 (and the C6 logger) in real time. We reconvene on results — the next model turn that matters is written against payment data, not desk analysis.
