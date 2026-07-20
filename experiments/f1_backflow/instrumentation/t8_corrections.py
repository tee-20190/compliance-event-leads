"""GPT Turn 8 §1.3/§1.4/§1.5 corrections — computed from the SAVED raw artifact (out/raw/open_pool.json),
not a fresh query, so results are exactly reconcilable with census v2. Analysis date frozen to the
census date 2026-07-20 (same S-pool definitions). Output: out/t8_corrections.json + stdout.
"""
import json, os
from statistics import median
from collections import defaultdict
from keys_f1 import canonical_key, opp_key

HERE = os.path.dirname(os.path.abspath(__file__))
TODAY = "2026-07-20"  # frozen to census v2 query date for reconcilability

rows = json.load(open(os.path.join(HERE, "out", "raw", "open_pool.json"), encoding="utf-8"))
def hdate(r): return (r.get("hearing_date") or "")[:10]
def status(r):
    s = (r.get("compliance_status") or "").strip()
    return s if s else "(blank)"

S1 = [r for r in rows if hdate(r) >= TODAY]

# --- 1.4: separate Penalty Due from blank ---
S2_strict = [r for r in S1 if status(r) == "Penalty Due"]      # pilot delivery definition
S2_blank  = [r for r in S1 if status(r) == "(blank)"]          # secondary research pool
S1_other  = [r for r in S1 if status(r) not in ("Penalty Due", "(blank)")]
status_counts_S1 = {}
for r in S1:
    status_counts_S1[status(r)] = status_counts_S1.get(status(r), 0) + 1

def grouped(pool, label):
    by_prop = defaultdict(lambda: {"AW51": 0, "AW52": 0})
    for r in pool:
        by_prop[canonical_key(r)][r.get("charge_1_code")] += 1
    n_props = len(by_prop)
    p_aw51 = sum(1 for v in by_prop.values() if v["AW51"] > 0)
    p_aw52 = sum(1 for v in by_prop.values() if v["AW52"] > 0)
    p_both = sum(1 for v in by_prop.values() if v["AW51"] > 0 and v["AW52"] > 0)
    tpp = sorted(v["AW51"] + v["AW52"] for v in by_prop.values())
    opps = set(opp_key(r) for r in pool)
    opps_51 = set(opp_key(r) for r in pool if r.get("charge_1_code") == "AW51")
    opps_52 = set(opp_key(r) for r in pool if r.get("charge_1_code") == "AW52")
    tk = len(pool)
    aw51_t = sum(1 for r in pool if r.get("charge_1_code") == "AW51")
    return {
        "label": label,
        "tickets": tk,
        "aw51_tickets": aw51_t, "aw52_tickets": tk - aw51_t,
        "aw51_share_of_tickets": round(aw51_t / tk, 4) if tk else None,
        "distinct_property_keys": n_props,
        "props_with_ge1_AW51": p_aw51,
        "props_with_ge1_AW52": p_aw52,
        "props_with_both": p_both,
        "share_props_with_AW51": round(p_aw51 / n_props, 4) if n_props else None,
        "share_props_with_AW52": round(p_aw52 / n_props, 4) if n_props else None,
        "share_props_with_both": round(p_both / n_props, 4) if n_props else None,
        "distinct_opportunity_keys": len(opps),
        "opportunity_keys_AW51": len(opps_51),
        "opportunity_keys_AW52": len(opps_52),
        "tickets_per_property": {"median": median(tpp) if tpp else None,
                                 "p90": tpp[int(len(tpp) * 0.9)] if tpp else None,
                                 "max": tpp[-1] if tpp else None},
    }

out = {
    "analysis_date_frozen": TODAY,
    "source_artifact": "out/raw/open_pool.json (census v2 pull, 2026-07-20T03:13 UTC)",
    "S1_status_breakdown": status_counts_S1,
    "S2_strict_PenaltyDue_future_hearing": grouped(S2_strict, "S2_strict"),
    "S2_blank_status_future_hearing": grouped(S2_blank, "S2_blank") if S2_blank else {"tickets": 0},
    "S1_other_status_future_hearing_tickets": len(S1_other),
    "note_1_5": ("standing stock only; gross first-seen inflow and qualified inflow come from "
                 "logs/f1_state.csv (first_seen) and the completed audit respectively"),
}
os.makedirs(os.path.join(HERE, "out"), exist_ok=True)
with open(os.path.join(HERE, "out", "t8_corrections.json"), "w", encoding="utf-8") as f:
    json.dump(out, f, indent=2)
print(json.dumps(out, indent=2))
