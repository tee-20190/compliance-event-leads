"""GPT Turn 10 §1-§2 — property-opportunity audit sheet v3.
Unit = one normalized property (canonical key) with >=1 active AW51/AW52 ticket in S2-strict.
Sample: 50 AW51 + 50 AW52 properties, borough-proportional within stratum, seed 20260720.
Aggregates underlying tickets per §1.2, adds §2.3 fields + Turn 8 manual schema, pre-computes
delivery-filter checks (§5) and HPD enrichment. Also emits observed hearing-status counts
(allowlist documentation) and standing-stock filter-survival counts.
Source: SAVED artifact out/raw/open_pool.json, analysis date frozen 2026-07-20.
Outputs: out/audit_opportunities_100_v3.csv, out/v3_summary.json
"""
import json, csv, os, random, urllib.request, urllib.parse
from collections import defaultdict, Counter
from datetime import date, timedelta
from keys_f1 import canonical_key

HERE = os.path.dirname(os.path.abspath(__file__))
TODAY = date(2026, 7, 20)                      # frozen to census v2 date
FLOOR = (TODAY + timedelta(days=14)).isoformat()
SEED = 20260720
HPD_REG = "https://data.cityofnewyork.us/resource/tesw-yqqr.json"
HPD_CON = "https://data.cityofnewyork.us/resource/feu5-w2e2.json"

def get(url, params):
    u = url + "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(u, headers={"User-Agent": "backflowleads-audit/3.0"})
    with urllib.request.urlopen(req, timeout=90) as r:
        return json.loads(r.read().decode("utf-8"))

from keys_f1 import norm_street
def hpd_lookup(house, boro, street_raw):
    try:
        if not house:
            return None
        cands = get(HPD_REG, {"$where": f"housenumber='{house}' AND upper(boro)='{boro}'", "$limit": 200})
        for c in cands:
            if norm_street(c.get("streetname")) == norm_street(street_raw):
                return c
    except Exception:
        return None
    return None

def hpd_contacts(regid):
    try:
        cons = get(HPD_CON, {"$where": f"registrationid='{regid}'", "$limit": 50})
        pref = ["HeadOfficer", "IndividualOwner", "CorporateOwner", "Officer", "Agent", "SiteManager"]
        cons.sort(key=lambda c: pref.index(c.get("type")) if c.get("type") in pref else 99)
        if cons:
            c = cons[0]
            nm = c.get("corporationname") or ((c.get("firstname") or "") + " " + (c.get("lastname") or "")).strip()
            return c.get("type"), nm
    except Exception:
        pass
    return "", ""

pool = json.load(open(os.path.join(HERE, "out", "raw", "open_pool.json"), encoding="utf-8"))
def hd(r): return (r.get("hearing_date") or "")[:10]
def vd(r): return (r.get("violation_date") or "")[:10]
S2 = [r for r in pool if hd(r) >= TODAY.isoformat()
      and (r.get("compliance_status") or "").strip() == "Penalty Due"]

# ---- group tickets by property ----
props = defaultdict(list)
for r in S2:
    props[canonical_key(r)].append(r)

def num(x):
    try: return float(x)
    except (TypeError, ValueError): return 0.0

status_counts = Counter(t.get("hearing_status") for t in S2)
# proposed allowlist per Turn 10 §5: active/rescheduled statuses; DEFAULTED allowed only because
# S2 membership guarantees a future hearing (documented separately for founder review)
ALLOW = {"NEW ISSUANCE", "RESCHEDULED"}
ALLOW_CONDITIONAL = {"DEFAULTED"}   # future hearing present by S2 construction

def prop_row(key, tickets):
    fams = set(t.get("charge_1_code") for t in tickets)
    fam = sorted(fams)[0] if len(fams) == 1 else "MIXED"
    fut_hearings = sorted(set(hd(t) for t in tickets))
    years = sorted(set(vd(t)[:4] for t in tickets))
    statuses = sorted(set(t.get("hearing_status") or "" for t in tickets))
    latest_status = max(tickets, key=lambda t: hd(t)).get("hearing_status") or ""
    t0 = tickets[0]
    total_balance = sum(num(t.get("balance_due")) for t in tickets)
    earliest_h = fut_hearings[0]
    passes_balance = total_balance > 0
    passes_runway = earliest_h >= FLOOR
    passes_status = any(s in ALLOW or s in ALLOW_CONDITIONAL for s in statuses)
    return {
        "property_key": key, "charge_family": fam,
        "source_ticket_count": len(tickets),
        "source_ticket_numbers": ";".join(sorted(t.get("ticket_number") or "" for t in tickets)),
        "earliest_violation_date": min(vd(t) for t in tickets),
        "latest_violation_date": max(vd(t) for t in tickets),
        "earliest_hearing_date": earliest_h, "latest_hearing_date": fut_hearings[-1],
        "hearing_status_set": ";".join(statuses),
        "compliance_status_set": ";".join(sorted(set(t.get("compliance_status") or "" for t in tickets))),
        "total_penalty_imposed": round(sum(num(t.get("penalty_imposed")) for t in tickets), 2),
        "total_balance_due": round(total_balance, 2),
        "respondent_name_set": ";".join(sorted(set((t.get("respondent_last_name") or "").strip() for t in tickets))),
        "property_address": " ".join(filter(None, [t0.get("violation_location_house"),
            t0.get("violation_location_street_name"), t0.get("violation_location_borough"),
            t0.get("violation_location_zip_code")])),
        "borough": (t0.get("violation_location_borough") or "").upper(),
        "house": t0.get("violation_location_house") or "",
        "street_raw": t0.get("violation_location_street_name") or "",
        "multiple_active_hearings": "Y" if len(fut_hearings) > 1 else "N",
        "multiple_violation_cycles": "Y" if len(years) > 1 else "N",
        # delivery-filter pre-checks (§5), data-side only:
        "passes_balance_gt0": "Y" if passes_balance else "N",
        "passes_hearing_ge_14d": "Y" if passes_runway else "N",
        "latest_hearing_status": latest_status,
        "passes_status_allowlist": "Y" if passes_status else "N",
        "passes_all_data_filters": "Y" if (passes_balance and passes_runway and passes_status) else "N",
    }

rows_by_key = {k: prop_row(k, ts) for k, ts in props.items()}
all_rows = list(rows_by_key.values())
filter_survival = {
    "properties_total": len(all_rows),
    "pass_balance_gt0": sum(1 for r in all_rows if r["passes_balance_gt0"] == "Y"),
    "pass_hearing_ge_14d": sum(1 for r in all_rows if r["passes_hearing_ge_14d"] == "Y"),
    "pass_status_allowlist": sum(1 for r in all_rows if r["passes_status_allowlist"] == "Y"),
    "pass_all_data_filters": sum(1 for r in all_rows if r["passes_all_data_filters"] == "Y"),
    "pass_all_by_family": dict(Counter(r["charge_family"] for r in all_rows if r["passes_all_data_filters"] == "Y")),
    "mixed_family_properties": sum(1 for r in all_rows if r["charge_family"] == "MIXED"),
}

# ---- stratified sample: 50 AW51 + 50 AW52 properties, borough-proportional, no repeats ----
random.seed(SEED)
def strat(fam, n):
    cand = [r for r in all_rows if r["charge_family"] == fam]
    by_boro = defaultdict(list)
    for r in cand:
        by_boro[r["borough"]].append(r)
    total = len(cand); out = []
    for b, lst in sorted(by_boro.items()):
        k = max(1, round(n * len(lst) / total)) if total else 0
        out += random.sample(lst, min(k, len(lst)))
    if len(out) < n:  # top up when per-borough rounding under-allocates
        chosen = set(r["property_key"] for r in out)
        rest = [r for r in cand if r["property_key"] not in chosen]
        out += random.sample(rest, min(n - len(out), len(rest)))
    random.shuffle(out)
    return out[:n]
sample = strat("AW51", 50) + strat("AW52", 50)
assert len(sample) == len(set(r["property_key"] for r in sample)) == 100, "sample must be 100 unique properties"

# ---- HPD enrichment per property ----
hpd_hits = 0
for i, r in enumerate(sample):
    reg = hpd_lookup(r["house"], r["borough"], r["street_raw"])
    ctype = cname = ""
    if reg:
        hpd_hits += 1
        ctype, cname = hpd_contacts(reg.get("registrationid"))
    r["hpd_registered"] = "Y" if reg else "N"
    r["identified_party_type"] = ("HPD:" + ctype) if ctype else ("Respondent" if r["respondent_name_set"] else "")
    r["identified_party_name"] = cname or r["respondent_name_set"].split(";")[0]
    if (i + 1) % 25 == 0:
        print(f"    HPD {i+1}/100, hits {hpd_hits}")

MANUAL = ["aggregate_record_complexity",            # Low/Medium/High per Turn 10 §2.3 (Low pre-filled when auto-certain)
    "deliver_as_one_property_lead", "reason_not_deliverable",
    "distinct_service_event_confidence", "property_owner_type",
    "generic_phone_found", "generic_email_found",
    "decision_maker_phone_found", "decision_maker_email_found",
    "contact_source", "contact_confidence", "enrichment_seconds",
    "likely_incumbent_visible", "likely_work_type", "commercial_quality_pregrade", "notes",
    "contact_role",   # Turn 12 §3: owner/managing_agent/officer/property_manager/general_office/other
    "objective_duplicate_reason"]  # Turn 14 §4: populated = objective duplication -> excluded from final
for i, r in enumerate(sample):
    r["n"] = i + 1
    for f in MANUAL:
        r[f] = ""
    if r["source_ticket_count"] == 1 and r["multiple_violation_cycles"] == "N":
        r["aggregate_record_complexity"] = "Low (auto: single ticket, single episode — revise if wrong)"
    r.pop("house"); r.pop("street_raw")

COLS = (["n", "property_key", "charge_family", "source_ticket_count", "source_ticket_numbers",
    "earliest_violation_date", "latest_violation_date", "earliest_hearing_date", "latest_hearing_date",
    "hearing_status_set", "latest_hearing_status", "compliance_status_set",
    "total_penalty_imposed", "total_balance_due", "respondent_name_set", "property_address", "borough",
    "multiple_active_hearings", "multiple_violation_cycles",
    "passes_balance_gt0", "passes_hearing_ge_14d", "passes_status_allowlist", "passes_all_data_filters",
    "hpd_registered", "identified_party_type", "identified_party_name"] + MANUAL)
dst = os.path.join(HERE, "out", "audit_opportunities_100_v3.csv")
with open(dst, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=COLS, extrasaction="ignore")
    w.writeheader(); w.writerows(sample)

summary = {
    "seed": SEED, "analysis_date_frozen": TODAY.isoformat(),
    "unit": "one normalized property with >=1 active ticket (S2-strict)",
    "sample": {"aw51_properties": 50, "aw52_properties": 50,
               "unique_property_keys": len(set(r["property_key"] for r in sample)),
               "hpd_registered": hpd_hits},
    "hearing_status_counts_S2_tickets": dict(status_counts.most_common()),
    "proposed_status_allowlist": sorted(ALLOW),
    "conditional_allow_future_hearing_required": sorted(ALLOW_CONDITIONAL),
    "standing_stock_filter_survival": filter_survival,
    "weights_for_combined_estimate": {"AW51": 0.466, "AW52": 0.534},
}
with open(os.path.join(HERE, "out", "v3_summary.json"), "w", encoding="utf-8") as f:
    json.dump(summary, f, indent=2)
print(json.dumps(summary, indent=2))
