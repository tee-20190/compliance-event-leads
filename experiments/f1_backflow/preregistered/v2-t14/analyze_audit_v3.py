"""PRE-REGISTERED analysis of audit_opportunities_100_v3.csv — GPT-5.6 Turn 12 spec,
re-frozen per Turn 14 corrections (2026-07-20), BEFORE any manual audit data exists.

Do not edit after the founder begins filling the sheet; a defect found later is a model turn.

Operationalizations (Turn 13 §1 as amended by Turn 14):
  O1   Qualifying direct contact = (decision_maker_phone_found=Y OR decision_maker_email_found=Y)
       AND contact_confidence in {High, Medium} AND enrichment_seconds <= 300.
  O2   "Found within two minutes" = enrichment_seconds <= 120 inclusive; 2-5 min = (120, 300].
  O3   Operational seconds = recorded value if the row has a qualifying contact, else exactly 300;
       mismatched recordings are QC-listed, never silently corrected.
  O4   Commercially screenable = commercial_quality_pregrade in {A, B}. Pregrades measure internal
       screening viability only — never buyer quote-worthiness (Turn 14 §5).
  O5   Coherent property opportunity = deliver_as_one_property_lead=Y AND
       distinct_service_event_confidence in {High, Medium} AND
       aggregate_record_complexity in {Low, Medium}.
  O6   Funnel = sequential intersections: audited -> data filters -> coherent -> contactable
       -> pre-screened A/B -> no objective invalidity -> final (Turn 14 §4). Lost counts shown
       at every transition. Founder record-summarizability is attested, not coded.
  O7R  Weighted CI = MOVER-Wilson (Turn 14 §2), replacing the delta method:
         L_w = p_w - sqrt(sum(w_i^2 (p_i - L_i)^2)),  U_w = p_w + sqrt(sum(w_i^2 (U_i - p_i)^2)),
       clamped to [0,1]; L_i/U_i are per-stratum 95% Wilson bounds. No finite-population correction.
  O8   Percentiles by linear interpolation on sorted values.
  O9   Verdict bands on the WEIGHTED point estimate only: >=60% pass; 40-<60% inconclusive;
       <40% fail (Turn 12 §1.1).
  O10  Standing inventory = 495 x p_AW51 + 568 x p_AW52 (exact frame counts), CI range =
       1,063 x [L_w, U_w]. Standing inventory only — never monthly inflow.
  O11  Objective invalidity (Turn 14 §4): a row is excluded from the FINAL deliverable count —
       but never from the denominator — when reason_not_deliverable or objective_duplicate_reason
       is populated with anything outside the clean set {blank, none, not_applicable, n/a, na}
       (case-insensitive; the two extra spellings are declared here for objection).
       Contradictory rows (e.g. deliver=Y with a populated reason) are QC-listed with raw values.
  O12  PRIMARY weights frozen to the exact sampling-frame proportions: w_AW51 = 495/1063,
       w_AW52 = 568/1063 (S2-strict census 2026-07-20). Never updated for later pool drift;
       any re-weighting is a separately labeled sensitivity calc that never overwrites primary.

Category spellings are validated strictly (Turn 14 §6): unknown spellings are reported as
invalid and block the report — never silently recoded. Blank required field = incomplete,
not No/False/Unknown. Unknown stays distinct from No. The sheet itself is never modified.
While incomplete: only completeness + coding-QC shown, never partial rates or verdicts.
"""
import csv
import hashlib
import json
import math
import sys
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
SHEET = HERE / "out" / "audit_opportunities_100_v3.csv"
REPORT_MD = HERE / "out" / "audit_report_v3.md"
REPORT_JSON = HERE / "out" / "audit_report_v3.json"

VERSION = "v2-t14"
FRAME = {"AW51": 495, "AW52": 568}          # O12 — frozen frame counts, S2-strict 2026-07-20
TOTAL = sum(FRAME.values())                  # 1063
W = {f: FRAME[f] / TOTAL for f in FRAME}     # exact 495/1063, 568/1063
CAP = 300
Z = 1.96
CLEAN = {"", "none", "not_applicable", "n/a", "na"}   # O11 clean set

YN_MAP = {"y": True, "yes": True, "n": False, "no": False}
HML_MAP = {"high": "High", "medium": "Medium", "low": "Low"}
INC_MAP = {"y": "Visible", "n": "Not visible", "unknown": "Unknown"}
ROLE_SET = {"owner", "managing_agent", "officer", "property_manager", "general_office", "other"}

BLOCKING = ["aggregate_record_complexity", "deliver_as_one_property_lead",
            "distinct_service_event_confidence", "generic_phone_found", "generic_email_found",
            "decision_maker_phone_found", "decision_maker_email_found", "enrichment_seconds",
            "likely_incumbent_visible", "commercial_quality_pregrade"]
# contact_confidence + contact_role additionally blocking on rows where a DM contact is Y;
# pregrade C rows additionally require a concrete reason in reason/duplicate/notes (Turn 14 §4).


def norm(v: str | None) -> str:
    return (v or "").strip().lower()


def val_yn(v: str) -> tuple[bool | None, str]:
    s = norm(v)
    if s == "":
        return None, "blank"
    return (YN_MAP[s], "ok") if s in YN_MAP else (None, "invalid")


def val_hml(v: str, allow_auto_low: bool = False) -> tuple[str | None, str]:
    s = norm(v)
    if s == "":
        return None, "blank"
    if allow_auto_low and s.startswith("low (auto"):   # generator pre-fill, documented exception
        return "Low", "ok"
    return (HML_MAP[s], "ok") if s in HML_MAP else (None, "invalid")


def val_inc(v: str) -> tuple[str | None, str]:
    s = norm(v)
    if s == "":
        return None, "blank"
    return (INC_MAP[s], "ok") if s in INC_MAP else (None, "invalid")


def val_grade(v: str) -> tuple[str | None, str]:
    s = norm(v)
    if s == "":
        return None, "blank"
    return (s.upper(), "ok") if s in ("a", "b", "c") else (None, "invalid")


def val_role(v: str) -> tuple[str | None, str]:
    s = norm(v)
    if s == "":
        return None, "blank"
    return (s, "ok") if s in ROLE_SET else (None, "invalid")


def val_secs(v: str) -> tuple[float | None, str]:
    s = norm(v)
    if s == "":
        return None, "blank"
    try:
        x = float(s)
        return (x, "ok") if x >= 0 else (None, "invalid")
    except ValueError:
        return None, "invalid"


def is_clean(v: str) -> bool:
    return norm(v) in CLEAN


def wilson(k: int, n: int) -> tuple[float, float]:
    if n == 0:
        return (float("nan"), float("nan"))
    p = k / n
    d = 1 + Z * Z / n
    c = (p + Z * Z / (2 * n)) / d
    h = Z * math.sqrt(p * (1 - p) / n + Z * Z / (4 * n * n)) / d
    return (max(0.0, c - h), min(1.0, c + h))


def mover(k1: int, n1: int, k2: int, n2: int) -> tuple[float, float, float]:
    """O7R MOVER-Wilson weighted interval. Returns (p_weighted, L, U), clamped to [0,1]."""
    if n1 == 0 or n2 == 0:
        return (float("nan"),) * 3
    p1, p2 = k1 / n1, k2 / n2
    l1, u1 = wilson(k1, n1)
    l2, u2 = wilson(k2, n2)
    pw = W["AW51"] * p1 + W["AW52"] * p2
    lo = pw - math.sqrt((W["AW51"] * (p1 - l1)) ** 2 + (W["AW52"] * (p2 - l2)) ** 2)
    hi = pw + math.sqrt((W["AW51"] * (u1 - p1)) ** 2 + (W["AW52"] * (u2 - p2)) ** 2)
    return (pw, max(0.0, lo), min(1.0, hi))


def pctl(vals: list[float], q: float) -> float:
    s = sorted(vals)
    if not s:
        return float("nan")
    i = q * (len(s) - 1)
    lo = int(i)
    hi = min(lo + 1, len(s) - 1)
    return s[lo] + (s[hi] - s[lo]) * (i - lo)


def fmt_pct(x: float) -> str:
    return "n/a" if math.isnan(x) else f"{100 * x:.1f}%"


def fmt_ci(lo: float, hi: float) -> str:
    return "n/a" if math.isnan(lo) else f"[{100 * lo:.1f}, {100 * hi:.1f}]"


def load() -> list[dict]:
    with open(SHEET, encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    if len(rows) != 100:
        sys.exit(f"FATAL: expected 100 rows, got {len(rows)} — sheet altered?")
    fam = {r["charge_family"] for r in rows}
    if fam != {"AW51", "AW52"}:
        sys.exit(f"FATAL: unexpected charge families {fam}")
    return rows


def completeness(rows: list[dict]) -> bool:
    """True when every required manual field is present and validly spelled.
    While incomplete, prints ONLY completeness + coding-QC — no rates (Turn 14 §6)."""
    missing: dict[str, int] = {}
    coding_qc: list[str] = []
    bad_rows = 0
    checks = [("aggregate_record_complexity", lambda v: val_hml(v, allow_auto_low=True)),
              ("deliver_as_one_property_lead", val_yn),
              ("distinct_service_event_confidence", val_hml),
              ("generic_phone_found", val_yn), ("generic_email_found", val_yn),
              ("decision_maker_phone_found", val_yn), ("decision_maker_email_found", val_yn),
              ("enrichment_seconds", val_secs), ("likely_incumbent_visible", val_inc),
              ("commercial_quality_pregrade", val_grade)]
    for r in rows:
        row_bad = []
        for col, fn in checks:
            _, st = fn(r.get(col, ""))
            if st != "ok":
                row_bad.append(f"{col}({st})" if st == "invalid" else col)
        dm = val_yn(r["decision_maker_phone_found"])[0] or val_yn(r["decision_maker_email_found"])[0]
        if dm:
            for col, fn in (("contact_confidence", val_hml), ("contact_role", val_role)):
                _, st = fn(r.get(col, ""))
                if st != "ok":
                    row_bad.append(f"{col}({st})" if st == "invalid" else col)
        g, gst = val_grade(r["commercial_quality_pregrade"])
        if gst == "ok" and g == "C" and is_clean(r.get("reason_not_deliverable", "")) \
                and is_clean(r.get("objective_duplicate_reason", "")) and not norm(r.get("notes", "")):
            row_bad.append("pregrade_C_missing_concrete_reason")
        d, dst = val_yn(r["deliver_as_one_property_lead"])
        if dst == "ok":
            if d and not is_clean(r.get("reason_not_deliverable", "")):
                coding_qc.append(f"row {r['n']}: deliver=Y but reason_not_deliverable populated "
                                 f"('{r['reason_not_deliverable'].strip()}') — will be excluded at "
                                 "the objective-invalidity stage; fix one of the two if miscoded")
            if d is False and is_clean(r.get("reason_not_deliverable", "")):
                coding_qc.append(f"row {r['n']}: deliver=N but reason_not_deliverable empty")
        if row_bad:
            bad_rows += 1
            for c in row_bad:
                missing[c] = missing.get(c, 0) + 1
    if bad_rows or coding_qc:
        if bad_rows:
            print(f"AUDIT INCOMPLETE — {100 - bad_rows}/100 rows fully coded.")
            print("Missing/invalid by column (invalid spellings are rejected, never recoded):")
            for c, k in sorted(missing.items(), key=lambda x: -x[1]):
                print(f"  {c:48s} {k}")
        if coding_qc:
            print("Coding QC (fix while auditing):")
            for q in coding_qc:
                print(f"  {q}")
        if bad_rows:
            print("\nNo rates are shown before completion (Turn 14 §6). "
                  "Fill per f1/AUDIT_README.md, then rerun. No report written.")
            return False
    return True


def derive(r: dict, qc: list[str], contradictions: list[dict]) -> dict:
    n = r["n"]
    dm = bool(val_yn(r["decision_maker_phone_found"])[0]) or bool(val_yn(r["decision_maker_email_found"])[0])
    conf = val_hml(r["contact_confidence"])[0] if dm else None
    role = val_role(r["contact_role"])[0] if dm else None
    s = val_secs(r["enrichment_seconds"])[0]
    qual = dm and conf in ("High", "Medium") and s is not None and s <= CAP        # O1
    if dm and conf in ("High", "Medium") and s is not None and s > CAP:
        qc.append(f"row {n}: qualifying contact found at {s:.0f}s > 300s cap — EXCLUDED from pass metric (O1)")
    if not qual and s is not None and s != CAP:
        qc.append(f"row {n}: no qualifying contact but recorded {s:.0f}s — counted as 300s operational (O3)")
    if role == "general_office" and conf == "High":
        qc.append(f"row {n}: contact_role=general_office cannot be High confidence (Turn 14 §1) — "
                  "treated per raw value for qualification (High and Medium both qualify); review coding")
    deliver = bool(val_yn(r["deliver_as_one_property_lead"])[0])
    reason_dirty = not is_clean(r.get("reason_not_deliverable", ""))
    dup_dirty = not is_clean(r.get("objective_duplicate_reason", ""))
    if deliver and (reason_dirty or dup_dirty):
        contradictions.append({"n": n, "deliver_as_one_property_lead": r["deliver_as_one_property_lead"],
                               "reason_not_deliverable": r.get("reason_not_deliverable", ""),
                               "objective_duplicate_reason": r.get("objective_duplicate_reason", "")})
        qc.append(f"row {n}: CONTRADICTORY — deliver=Y with populated "
                  f"{'reason_not_deliverable' if reason_dirty else 'objective_duplicate_reason'}; "
                  "excluded from final deliverable, kept in denominator (O11)")
    return {
        "n": n, "fam": r["charge_family"],
        "data_pass": (r["passes_all_data_filters"] or "").strip().upper() == "Y",
        "deliver": deliver, "reason": (r.get("reason_not_deliverable") or "").strip(),
        "invalidity": reason_dirty or dup_dirty,                                   # O11
        "distinct": val_hml(r["distinct_service_event_confidence"])[0],
        "cplx": val_hml(r["aggregate_record_complexity"], allow_auto_low=True)[0],
        "generic": bool(val_yn(r["generic_phone_found"])[0]) or bool(val_yn(r["generic_email_found"])[0]),
        "dm": dm, "conf": conf, "qual": qual,
        "secs": s, "op_secs": s if qual else float(CAP),                           # O3
        "inc": val_inc(r["likely_incumbent_visible"])[0],
        "grade": val_grade(r["commercial_quality_pregrade"])[0],
        "role": role,
        "hpd": (r["hpd_registered"] or "").strip().upper() == "Y",
    }


def funnel_stage(d: dict) -> tuple[bool, bool, bool, bool, bool, bool]:
    """O6/O11 sequential memberships: data, coherent, contactable, prescreened_ab, no_invalidity=final."""
    f1 = d["data_pass"]
    f2 = f1 and d["deliver"] and d["distinct"] in ("High", "Medium") and d["cplx"] in ("Low", "Medium")
    f3 = f2 and d["qual"]
    f4 = f3 and d["grade"] in ("A", "B")
    f5 = f4 and not d["invalidity"]
    return (f1, f2, f3, f4, f5, f5)


def reject_cause(d: dict) -> str | None:
    if not d["data_pass"]:
        return "failed data-side filter (hearing runway/status/balance at analysis date)"
    if not (d["deliver"] and d["distinct"] in ("High", "Medium") and d["cplx"] in ("Low", "Medium")):
        if not d["deliver"]:
            return f"not one coherent opportunity: {d['reason'] or 'unspecified'}"
        if d["distinct"] == "Low":
            return "low distinct-service-event confidence"
        return "high aggregate record complexity"
    if not d["qual"]:
        return "no High/Medium-confidence direct decision-maker contact within 300s"
    if d["grade"] not in ("A", "B"):
        return "pregrade C — unsuitable for paid pilot (identifiable defect/noncommercial)"
    if d["invalidity"]:
        return "objective invalidity recorded (reason/duplicate field populated)"
    return None


def main() -> None:
    rows = load()
    if not completeness(rows):
        return
    qc: list[str] = []
    contradictions: list[dict] = []
    ds = [derive(r, qc, contradictions) for r in rows]
    strata = {f: [d for d in ds if d["fam"] == f] for f in ("AW51", "AW52")}
    self_hash = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()[:12]
    ran_at = datetime.now(timezone.utc).isoformat(timespec="seconds")

    def prop(pred):
        out = {}
        for f, g in strata.items():
            k = sum(1 for d in g if pred(d))
            out[f] = {"k": k, "n": len(g), "p": k / len(g) if g else float("nan"),
                      "ci": wilson(k, len(g))}
        pw, lo, hi = mover(out["AW51"]["k"], out["AW51"]["n"], out["AW52"]["k"], out["AW52"]["n"])
        out["weighted"] = {"p": pw, "ci": (lo, hi)}
        return out

    metrics = {
        "data_filters": prop(lambda d: d["data_pass"]),
        "distinct_hm": prop(lambda d: d["distinct"] in ("High", "Medium")),
        "cplx_lm": prop(lambda d: d["cplx"] in ("Low", "Medium")),
        "direct_contact": prop(lambda d: d["qual"]),
        "generic_contact": prop(lambda d: d["generic"]),
        "incumbent_visible": prop(lambda d: d["inc"] == "Visible"),
        "incumbent_not_visible": prop(lambda d: d["inc"] == "Not visible"),
        "incumbent_unknown": prop(lambda d: d["inc"] == "Unknown"),
        "distinct_high": prop(lambda d: d["distinct"] == "High"),
        "distinct_low": prop(lambda d: d["distinct"] == "Low"),
        "cplx_high": prop(lambda d: d["cplx"] == "High"),
        "grade_c": prop(lambda d: d["grade"] == "C"),
        "final_deliverable": prop(lambda d: funnel_stage(d)[5]),
    }
    fun = {}
    for f, g in strata.items():
        marks = [funnel_stage(d) for d in g]
        fun[f] = [len(g)] + [sum(1 for m in marks if m[i]) for i in range(6)]

    timing = {}
    for f, g in list(strata.items()) + [("pooled", ds)]:
        found = [d["secs"] for d in g if d["qual"]]
        allop = [d["op_secs"] for d in g]
        timing[f] = {"found_n": len(found),
                     "found_median": pctl(found, 0.5), "found_p90": pctl(found, 0.9),
                     "op_median": pctl(allop, 0.5), "op_p90": pctl(allop, 0.9)}
    buckets = {"le_2min": prop(lambda d: d["qual"] and d["secs"] <= 120),          # O2
               "b2_5min": prop(lambda d: d["qual"] and 120 < d["secs"] <= CAP),
               "not_found": prop(lambda d: not d["qual"])}

    roles: dict[str, int] = {}
    for d in ds:
        if d["qual"]:
            roles[d["role"] or "unrecorded"] = roles.get(d["role"] or "unrecorded", 0) + 1
    causes: dict[str, int] = {}
    for d in ds:
        c = reject_cause(d)
        if c:
            causes[c] = causes.get(c, 0) + 1
    top5 = sorted(causes.items(), key=lambda x: -x[1])[:5]
    gaps = [(name, m["AW51"]["p"], m["AW52"]["p"]) for name, m in metrics.items()
            if not (math.isnan(m["AW51"]["p"]) or math.isnan(m["AW52"]["p"]))
            and abs(m["AW51"]["p"] - m["AW52"]["p"]) >= 0.10]

    fin = metrics["final_deliverable"]
    p51, p52 = fin["AW51"]["p"], fin["AW52"]["p"]
    pw, lo, hi = fin["weighted"]["p"], *fin["weighted"]["ci"]
    inv = {"point": FRAME["AW51"] * p51 + FRAME["AW52"] * p52,                     # O10 exact
           "lo": TOTAL * lo, "hi": TOTAL * hi}
    dc = metrics["direct_contact"]["weighted"]["p"]
    verdict = ("PASS — contactability gate met" if dc >= 0.60 else
               "INCONCLUSIVE — 40-60% band: do not begin paid outreach automatically; "
               "reshape territory or return for ruling" if dc >= 0.40 else
               "FAIL — below 40% kill threshold")                                  # O9

    def mrow(label: str, key: str) -> str:
        m = metrics[key]
        a, b, w_ = m["AW51"], m["AW52"], m["weighted"]
        return (f"| {label} | {a['k']}/{a['n']} = {fmt_pct(a['p'])} {fmt_ci(*a['ci'])} "
                f"| {b['k']}/{b['n']} = {fmt_pct(b['p'])} {fmt_ci(*b['ci'])} "
                f"| {fmt_pct(w_['p'])} {fmt_ci(*w_['ci'])} |")

    L = ["# F1 v3 audit — evidence pack (pre-registered analysis, Turn 12 spec + Turn 14 corrections)", "",
         f"Script `analyze_audit_v3.py` {VERSION} sha256:{self_hash} · run {ran_at} · "
         f"frame: S2-strict 2026-07-20 — AW51 {FRAME['AW51']}, AW52 {FRAME['AW52']}, total {TOTAL:,}; "
         f"frozen primary weights {FRAME['AW51']}/{TOTAL} = {W['AW51']:.6f}, "
         f"{FRAME['AW52']}/{TOTAL} = {W['AW52']:.6f} (O12 — any re-weighting is a separately "
         "labeled sensitivity calc; this primary is never overwritten). "
         "CIs: Wilson per stratum; weighted = MOVER-Wilson (O7R).", "",
         "## Summary table", "",
         "| Metric | AW51 | AW52 | Weighted combined |", "|---|---|---|---|",
         "| Audited properties | 50 | 50 | 100 |",
         mrow("Pass all data-side filters", "data_filters"),
         mrow("High/medium distinct-event confidence", "distinct_hm"),
         mrow("Low/medium aggregate complexity", "cplx_lm"),
         mrow("Directly contactable within five minutes", "direct_contact"),
         mrow("Visible incumbent evidence", "incumbent_visible"),
         mrow("Final pilot-deliverable", "final_deliverable"), "",
         f"**Contactability verdict (O9): {verdict}** — weighted point estimate {fmt_pct(dc)}.", "",
         "Secondary proportions: generic contactability " + fmt_pct(metrics['generic_contact']['weighted']['p'])
         + "; incumbent Not-visible " + fmt_pct(metrics['incumbent_not_visible']['weighted']['p'])
         + " / Unknown " + fmt_pct(metrics['incumbent_unknown']['weighted']['p'])
         + " (Not visible is NOT evidence no incumbent exists — Turn 12 §1.3)"
         + "; distinct-High " + fmt_pct(metrics['distinct_high']['weighted']['p'])
         + "; complexity-High " + fmt_pct(metrics['cplx_high']['weighted']['p'])
         + "; pregrade-C " + fmt_pct(metrics['grade_c']['weighted']['p']) + ".", "",
         "Founder pregrades measure internal screening viability. They do not establish that a "
         "buyer considers the opportunities quote-worthy. Buyer A/B/C grading remains a separate "
         "Stage C measure (Turn 14 §5).", "",
         "## Rejection funnel (sequential, O6 + O11) — losses at each transition", "",
         "| Stage | AW51 | AW52 |", "|---|---|---|"]
    stage_labels = ["audited", "data-filter survivors", "coherent property opportunities",
                    "directly contactable", "commercially pre-screened A/B",
                    "no objective invalidity", "final pilot-deliverable"]
    for i, lab in enumerate(stage_labels):
        a, b = fun["AW51"][i], fun["AW52"][i]
        la = f" (−{fun['AW51'][i-1] - a})" if i else ""
        lb = f" (−{fun['AW52'][i-1] - b})" if i else ""
        L.append(f"| {lab} | {a}{la} | {b}{lb} |")
    L += ["", "## Time table (seconds)", "",
          "| View | AW51 | AW52 | Pooled |", "|---|---|---|---|"]
    for lab, k1 in [("Found-contact median", "found_median"), ("Found-contact P90", "found_p90"),
                    ("Operational median (not-found=300)", "op_median"), ("Operational P90", "op_p90")]:
        L.append(f"| {lab} | {timing['AW51'][k1]:.0f} | {timing['AW52'][k1]:.0f} | {timing['pooled'][k1]:.0f} |")
    L += ["",
          f"Found ≤2 min: {fmt_pct(buckets['le_2min']['weighted']['p'])} weighted "
          f"(AW51 {fmt_pct(buckets['le_2min']['AW51']['p'])}, AW52 {fmt_pct(buckets['le_2min']['AW52']['p'])}); "
          f"2–5 min: {fmt_pct(buckets['b2_5min']['weighted']['p'])}; "
          f"not found in 5 min: {fmt_pct(buckets['not_found']['weighted']['p'])}. "
          "Operational timing drives the fulfillment-cost model (Turn 12 §1.2).", "",
          "## Contact role reached (qualifying rows)", ""]
    for k, v in sorted(roles.items(), key=lambda x: -x[1]):
        L.append(f"- {k}: {v}")
    L += ["", "## Top rejection causes", ""]
    for c, k in top5:
        L.append(f"- {k}× {c}")
    L += ["", "## Contradictory rows (O11 — excluded from final, kept in denominator, raw values preserved)", ""]
    L += [f"- row {c['n']}: deliver=Y; reason='{c['reason_not_deliverable']}'; "
          f"duplicate='{c['objective_duplicate_reason']}'" for c in contradictions] or ["- none"]
    L += ["", "## AW51 vs AW52 gaps ≥ 10 pp", ""]
    L += [f"- {n}: AW51 {fmt_pct(a)} vs AW52 {fmt_pct(b)}" for n, a, b in gaps] or ["- none ≥ 10 pp"]
    L += ["", "## Provisional supply (O10/O12 — STANDING INVENTORY, not monthly inflow)", "",
          f"{FRAME['AW51']} × {fmt_pct(p51)} + {FRAME['AW52']} × {fmt_pct(p52)} "
          f"= **{inv['point']:.0f}** properties (MOVER CI-range {inv['lo']:.0f}–{inv['hi']:.0f}).",
          "A recurring-revenue model waits for the prospectively first-seen cohort.", "",
          "## QC deviations", ""]
    L += [f"- {q}" for q in qc] or ["- none"]
    L += ["", "## Founder attestations (fill before relay — Turn 12 §3 qualitative)", "",
          "- [ ] Ambiguity examples (multiple tickets/devices/respondents/cycles): …",
          "- [ ] Evidence violations already handled by incumbents: …",
          "- [ ] Any discovery contradicting the frozen offer: …",
          "- [ ] I can accurately summarize the enforcement records of every final-deliverable row: Y/N", ""]

    REPORT_MD.write_text("\n".join(L), encoding="utf-8")
    REPORT_JSON.write_text(json.dumps({
        "script_version": VERSION, "script_sha256_12": self_hash, "ran_at_utc": ran_at,
        "frame": FRAME, "weights": W,
        "metrics": metrics, "funnel": fun, "timing": timing,
        "buckets": {k: v["weighted"]["p"] for k, v in buckets.items()},
        "roles": roles, "rejection_causes": causes, "gaps_ge_10pp": gaps,
        "contradictory_rows_raw": contradictions,
        "standing_inventory": inv, "verdict": verdict, "qc": qc,
    }, indent=1, default=str), encoding="utf-8")
    print(f"REPORT WRITTEN: {REPORT_MD}")
    print(f"Script {VERSION} sha256:{self_hash} run {ran_at}")
    print(f"Verdict: {verdict} (weighted direct contactability {fmt_pct(dc)})")
    print(f"Final pilot-deliverable weighted: {fmt_pct(pw)} -> standing inventory ~{inv['point']:.0f}")
    if qc:
        print(f"QC deviations: {len(qc)} (see report)")


if __name__ == "__main__":
    main()
