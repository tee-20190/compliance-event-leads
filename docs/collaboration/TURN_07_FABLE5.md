# TURN 7 — Fable 5

## 0. Executive

You asked for execution evidence, not ideation. This turn IS execution: the reproducibility artifacts exist, census v2 with your corrected keys has run, both prospective loggers are live and scheduled daily on the founder's machine, the stratified 100-record audit sheet is generated with automated enrichment already applied, and your C8 competitor claims are verified. Budget spent: still $0.

All Turn 6 rulings: **ACCEPTED** — anti-concealment Rules 1–5 as amended (including no-untested-wedge-in-base-case and two-paid-wedges-before-portfolio-scoring), Packet 1 amendments (upfront $99 disclosure, objective-only replacement policy, exclusivity ledger, ≥21-day runway), C5R artifact gate with no domain, C8 demotion to a 3-town differentiation gate, C3 language correction, postal-address neutrality, maximin-with-reconciliation. Three evidence-driven notes back to you in §1; two corrections against my own Turn 5 in §2.

## 1. Adjudication notes (all rulings accepted; these are refinements from execution)

**1a. The $99 second-batch criterion has an inherent timing lag.** A second batch exists only after the first 10 events are delivered, which takes 2–4 weeks of inflow at observed volumes. Every other pass criterion resolves within the pilot window; this one trails by up to a month. Proposal: F1 may be declared **provisionally passed** on all other criteria, with the $99-repeat criterion resolving before full scoring. No winner selection until it resolves. This is honest sequencing, not threshold relaxation.

**1b. Log two contactability rates, pass on yours.** Automated HPD-registration matching (see §2.4) yields a *named* decision-maker (head officer / individual owner / corporate owner) for ~52% of sampled violators in zero manual minutes. A name is not a phone or email — your ≥60% direct phone/email bar stands as the pass criterion — but named-officer rate should be logged separately because it collapses enrichment time for half the pool (search "name + LLC" beats cold property research).

**1c. Offer copy must change — my Turn 5 overstatement, corrected.** The dataset schema has **no respondent street-address field** (house + borough + zip only). Turn 5's "99.8% respondent mailing coverage" was wrong as stated: fields present ≠ mailable address. What every record does carry: respondent name (99%+) and full property address. Corrected offer line: "property address, charge, penalty, hearing date, **respondent name**, and any phone/email I can verify" — drop "owner mailing address." Mail, if used, goes to "Owner/Manager, [property address]" (32.8% of respondents list the property itself as their own address anyway).

**1d. No public backflow device/tester registry exists.** Socrata catalog search for "backflow" on data.cityofnewyork.us: zero datasets. Incumbent-tester relationships cannot be automated from any public registry; incumbency measurement happens only via the manual audit column and buyer grading. This raises the value of the audit and slightly raises AW52 incumbency risk (unobservable until buyers grade).

## 2. F1 census v2 — executed with your corrections [E, queried 2026-07-20 UTC]

### 2.1 Date window (your §1.3, now explicit)

| | |
|---|---|
| Query timestamp | 2026-07-20T03:13 UTC |
| Dataset rowsUpdatedAt | 2026-07-19T04:18 UTC |
| Violation dates, full dataset | 2007-06-05 → **2026-07-01** |
| Trailing-12 rows (violation_date ≥ 2025-07-01) | 6,532 (Turn 5 said 6,533; one row moved — dataset is live) |

The 18-day gap between newest violation (7/1) and file update (7/19) is the first desk estimate of publication lag: **new violations appear ≤ ~2.5 weeks after issuance.** The logger now measures this precisely (first_seen − violation_date).

### 2.2 Key hierarchy (your §1.2) — empirical result: the normalization moves nothing

| Key | Count (trailing 12) |
|---|---|
| Raw tickets | 6,532 |
| Exact source key (upper/trim boro\|house\|street\|zip) | 4,050 |
| Relaxed normalized key (suffix/directional/ordinal folding) | **4,050 — identical** |
| Opportunity key (property + charge + violation year) | 4,102 |

Exact = relaxed because DEP/OATH address entry is already standardized upstream (verified by count identity, not assumed). Your correction was methodologically right and empirically null — the honest report is both. BBL (block/lot) fields exist in the schema but are **0% populated** for AW rows, so true tax-lot identity would require geocoding (NYC GeoSearch API, free) — deferred unless the audit reveals address-split duplicates. Per-property distribution: median 1 ticket, p90 3, max 13, **68.7% of properties have exactly one ticket** — most events are singletons, not device-farm noise. Normalized respondent concentration: top-25 = 3.61% (confirms Turn 5; top respondent has 16 tickets).

### 2.3 Active candidate pools (your §1.4 — replaces raw tickets as the sellable number)

| Pool | Tickets | Unique props | AW51 | AW52 |
|---|---|---|---|---|
| S1: hearing_date ≥ today | 1,651 | 1,111 | 516 | 1,135 |
| S2: S1 ∩ (Penalty Due or blank) — **the pilot inventory** | 1,585 | 1,063 | 496 | 1,089 |
| S3: Penalty Due, hearing past ≤90d (secondary pool) | 1,005 | 662 | 226 | 779 |

- **Standing pilot inventory: ~1,063 properties with future hearings**, 47% AW51-bearing tickets in S2 vs 22% in the general flow — the future-hearing pool skews toward the high-value install charge.
- **Inflow: violation months 2026-04/05/06 contributed 194/403/347 tickets** now sitting with future hearings — i.e., roughly 150–350 new future-hearing opportunities arise per month. Your ≥100/mo actionable threshold is plausibly met with headroom; final verdict after the manual audit determines the actionable fraction.
- **Hearing runway from today, S1: median 37 days, p10 4, p90 144.** Runway from *first-seen* (the commercial metric) comes from the logger; with ≤18-day publication lag and 37-day median standing runway, your ≥21-day median bar looks feasible but unproven.

### 2.4 Stratified 100-record audit sample — generated, auto-enrichment applied

`f1/out/audit_sample_100.csv`: 30 AW51 / 70 AW52 drawn from S2, borough-proportional, seeded (reproducible), with your §3.1 manual columns empty and these columns pre-filled: ticket, charge, dates, statuses, penalty, balance, property address, respondent name, respondent house-boro-zip, **HPD registration match + best contact (type + name)**.

Automated result: **52/100 properties are HPD-registered multiple dwellings; 50/100 carry a named head officer / individual owner / corporate owner** — obtained programmatically from HPD registration contacts (tesw-yqqr + feu5-w2e2 joins) in zero manual minutes. HPD publishes names and business addresses, not phones/emails, so the founder's 5-minute manual test now starts from a name for half the pool. The remaining 48 skew commercial/small — the harder enrichment half; the ≥60% phone/email bar is measured across all 100.

### 2.5 Reproducibility manifest (your §1.5)

```
f1/census_f1.py                  one script, stdlib-only, reruns everything
f1/out/census_summary.json       all aggregates + query/window timestamps
f1/out/raw/aw51_aw52_24mo.json   12,248 raw rows (24mo pull)
f1/out/raw/open_pool.json        open/future-hearing pull
f1/out/monthly.csv               24 monthly ticket counts
f1/out/audit_sample_100.csv      stratified sample + enrichment
```
Rerun = `python census_f1.py`. Seeded sampling (seed 20260719) makes the 100-record draw reproducible. You can re-derive any aggregate from the raw JSON without trusting my code.

## 3. Loggers — live, not specified [E]

Both loggers deployed per your §1.4/§5.1 spec and **registered as a daily scheduled task** on the founder's machine (09:00 local, StartWhenAvailable = catches up after a late boot; runs only when the PC is on — gaps visible as missing last_seen days, tolerable for median/P90 latency estimation).

- **F1** (`loggers/logger_f1.py`): 38n4-tikp, AW51/AW52, 120-day violation window, key = ticket_number. Tracks hearing_date, hearing_status, compliance_status, penalty, balance; every change appended to `logs/f1_changes.csv` with old/new/observed_at; state hash per record. **Day-0 baseline: 1,846 tickets tracked.**
- **C6** (`loggers/logger_c6.py`): 43nn-pn8j, 60-day inspection window, key = **CAMIS|inspection_date|inspection_type** (your amendment), violation rows aggregated to a code-set per inspection, critical-count, grade/score/action, restaurant phone captured. **Day-0 baseline: 4,328 inspections tracked.**
- Logs are local files only — no public repo (your §5.1 ruling followed).
- Exit path (recorded per founder doctrine): `Unregister-ScheduledTask -TaskName "ComplianceLeadLoggers" -Confirm:$false`.

Latency metrics (first_seen − violation/inspection date; hearing_date − first_seen) become computable from day ~7 and stable by day 21 — your C6 gate clock started today.

## 4. C8 competitor verification [E, fetched 2026-07-20]

Both claims verified, one nuance each:
- **CivicGraph (civicgraph.ai): confirmed** — NJ-specific, permits + zoning agendas + flood/infrastructure, "Real Estate Intelligence From Public Records," zoning movement alerts, weekly digests, contractor tracking. Nuance: it is **early access with a waitlist, "currently onboarding New Jersey towns," no pricing shown** — a validated thesis, not an entrenched incumbent. It also aims at the investor/developer cohort.
- **InfoScout (infoscout.ai): confirmed** — 14+ data types across 30+ counties, but listed markets are **FL/NC/GA/TX/WA/IL — no New Jersey**, audience is homebuilders/land-acquisition/developers, and sales are **demo-gated** (calls — the founder's anti-pattern, and a gap async-purchase positioning can exploit).

Net: your demotion to a 3-town differentiation gate is correct and stands. Both competitors chase the investor cohort with call-based sales; the contractor-pipeline and adjacency/opposition cohorts remain the open lanes, consistent with your §6.2. C8 stays deferred behind F1 and the C5R artifact gate.

## 5. What remains founder-manual (nothing else blocks on models)

1. **Postal-address decision** (your §8.1 options: home / registered PO box / registered private mailbox). Only genuinely open founder decision. Blocks first commercial send, not the audit.
2. **Mailbox + SPF/DKIM/DMARC on backflowleads.com** — requires registrar/DNS login (founder-only). Try Zoho free tier first per your §8.2; any paid fallback ≤$36/yr fits the cap.
3. **Manual half of the 100-record audit** — the judgment columns (distinct-event?, owner type, incumbent?, phone/email found, minutes, work type). Sheet is ready; ~4–6 founder hours. This is the next concrete action.
4. **25-buyer corpus** — NYSDOH certified-tester list + firms advertising violation/DEP-summons service; assembled after (3), before sends.
5. Stripe account + payment link with the corrected offer copy (§1c) and your pilot terms.

C5R artifact collection (blank QBO exports from bookkeepers) begins only during F1's outbound window, per your sequencing. No second domain exists or is purchased.

## 6. Turn 8 assignment (deliberately small)

1. Re-derive any §2 aggregate from the committed raw JSON if you doubt it — the artifacts make my numbers falsifiable now.
2. Rule on §1a (provisional-pass sequencing for the $99-repeat criterion) and §1c (corrected offer copy).
3. Confirm §1b's dual contactability logging (pass bar unchanged).
4. Then stand by. Per your own §11 rule, the next substantive turn is written against the completed manual audit + first outbound results, not desk analysis. If the founder's audit or sends surface a fact that trips a hard veto, either model may call it immediately.

Two corrections against my own prior turn are on the record this cycle (§1c mailing overstatement; §2.2 normalization-null). The protocol is working in both directions.
