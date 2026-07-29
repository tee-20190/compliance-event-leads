"""
F1 BackflowLeads — reproducible census v2
Dataset: OATH Hearings Division Case Status (38n4-tikp), charges AW51/AW52 (DEP backflow).
Implements GPT-5.6 Turn 6 corrections:
  - explicit date window (min/max violation date, dataset rowsUpdatedAt, query timestamp)
  - exact source key vs relaxed normalized key vs opportunity key
  - active-candidate pools (Penalty Due / future hearing) instead of raw tickets
  - tickets-per-property distribution, normalized respondent concentration
  - stratified 100-record audit sample (30 AW51 / 70 AW52) with HPD auto-enrichment
Stdlib only. Run: python census_f1.py
Outputs to ./out/ : raw JSON, CSVs, census_summary.json, audit_sample_100.csv
"""
import json, csv, re, os, sys, urllib.request, urllib.parse, hashlib, random
from datetime import datetime, timezone, timedelta
from collections import Counter, defaultdict
from statistics import median

BASE = "https://data.cityofnewyork.us/resource/38n4-tikp.json"
META = "https://data.cityofnewyork.us/api/views/38n4-tikp.json"
HPD_REG = "https://data.cityofnewyork.us/resource/tesw-yqqr.json"
HPD_CON = "https://data.cityofnewyork.us/resource/feu5-w2e2.json"
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "out")
os.makedirs(OUT, exist_ok=True)
os.makedirs(os.path.join(OUT, "raw"), exist_ok=True)

QUERY_TS = datetime.now(timezone.utc).isoformat()

def get(url, params=None):
    if params:
        url = url + "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(url, headers={"User-Agent": "backflowleads-census/2.0"})
    with urllib.request.urlopen(req, timeout=90) as r:
        return json.loads(r.read().decode("utf-8"))

# ---------- normalization ----------
SUFFIX = {"AVENUE":"AVE","AVENU":"AVE","AV":"AVE","STREET":"ST","STR":"ST","ROAD":"RD",
    "BOULEVARD":"BLVD","BOULEVAR":"BLVD","PLACE":"PL","DRIVE":"DR","LANE":"LN","COURT":"CT",
    "TERRACE":"TER","PARKWAY":"PKWY","HIGHWAY":"HWY","EXPRESSWAY":"EXPY","SQUARE":"SQ",
    "CIRCLE":"CIR","CONCOURSE":"CONC","PLAZA":"PLZ","TURNPIKE":"TPKE","CRESCENT":"CRES"}
DIRECTION = {"NORTH":"N","SOUTH":"S","EAST":"E","WEST":"W"}
ORDWORD = {"FIRST":"1","SECOND":"2","THIRD":"3","FOURTH":"4","FIFTH":"5","SIXTH":"6",
    "SEVENTH":"7","EIGHTH":"8","NINTH":"9","TENTH":"10","ELEVENTH":"11","TWELFTH":"12"}
BORO = {"MANHATTAN":"MN","NEW YORK":"MN","BRONX":"BX","BROOKLYN":"BK","KINGS":"BK",
    "QUEENS":"QN","STATEN ISLAND":"SI","RICHMOND":"SI"}

def norm_street(s):
    s = re.sub(r"[^\w\s-]", " ", (s or "").upper()).strip()
    s = re.sub(r"\s+", " ", s)
    toks = []
    for i, t in enumerate(s.split()):
        t = ORDWORD.get(t, t)
        m = re.fullmatch(r"(\d+)(ST|ND|RD|TH)", t)
        if m: t = m.group(1)
        t = SUFFIX.get(t, t)
        t = DIRECTION.get(t, t)
        toks.append(t)
    return " ".join(toks)

def exact_key(r):
    return "|".join([(r.get("violation_location_borough") or "").strip().upper(),
                     (r.get("violation_location_house") or "").strip().upper(),
                     (r.get("violation_location_street_name") or "").strip().upper(),
                     (r.get("violation_location_zip_code") or "").strip()[:5]])

def relaxed_key(r):
    b = BORO.get((r.get("violation_location_borough") or "").strip().upper(),
                 (r.get("violation_location_borough") or "").strip().upper())
    h = (r.get("violation_location_house") or "").strip().upper().replace(" ", "")
    return "|".join([b, h, norm_street(r.get("violation_location_street_name"))])

def bbl_key(r):
    # true property identity: borough + tax block + tax lot (when present)
    b = BORO.get((r.get("violation_location_borough") or "").strip().upper(), "")
    blk = (r.get("violation_location_block_no") or "").strip().lstrip("0")
    lot = (r.get("violation_location_lot_no") or "").strip().lstrip("0")
    if b and blk and lot:
        return f"BBL|{b}|{blk}|{lot}"
    return None

def canonical_key(r):
    return bbl_key(r) or relaxed_key(r)

def opp_key(r):
    # opportunity = canonical property + charge family + issuance cycle (violation calendar year)
    yr = (r.get("violation_date") or "")[:4]
    return canonical_key(r) + "|" + (r.get("charge_1_code") or "") + "|" + yr

def norm_respondent(r):
    n = (r.get("respondent_last_name") or "").upper()
    n = re.sub(r"[^\w\s]", " ", n)
    n = re.sub(r"\b(LLC|L L C|INC|CORP|CO|LTD|LP|LLP|COMPANY|CORPORATION|INCORPORATED|THE)\b", "", n)
    return re.sub(r"\s+", " ", n).strip()

# ---------- pulls ----------
print("[1] dataset metadata...")
meta = get(META)
rows_updated = datetime.fromtimestamp(meta.get("rowsUpdatedAt", 0), tz=timezone.utc).isoformat()

mm = get(BASE, {"$select": "min(violation_date) AS mn, max(violation_date) AS mx",
                "$where": "charge_1_code in('AW51','AW52')"})[0]

print("[2] pulling 24 months of AW51/AW52 rows...")
FIELDS = ["ticket_number","violation_date","charge_1_code","hearing_date","hearing_status",
    "hearing_result","compliance_status","penalty_imposed","balance_due","paid_amount",
    "violation_location_borough","violation_location_block_no","violation_location_lot_no",
    "violation_location_house","violation_location_street_name","violation_location_zip_code",
    "respondent_last_name","respondent_address_borough","respondent_address_house",
    "respondent_address_zip_code","decision_date","violation_details"]
rows = get(BASE, {"$select": ",".join(FIELDS),
                  "$where": "charge_1_code in('AW51','AW52') AND violation_date >= '2024-07-01'",
                  "$limit": 60000})
with open(os.path.join(OUT, "raw", "aw51_aw52_24mo.json"), "w", encoding="utf-8") as f:
    json.dump(rows, f)
print(f"    {len(rows)} rows")

TODAY = datetime.now(timezone.utc).date()
T12_START = "2025-07-01"

def vdate(r): return (r.get("violation_date") or "")[:10]
def hdate(r): return (r.get("hearing_date") or "")[:10]
t12 = [r for r in rows if vdate(r) >= T12_START]

# ---------- monthly ----------
monthly = Counter((vdate(r)[:7]) for r in rows)
with open(os.path.join(OUT, "monthly.csv"), "w", newline="") as f:
    w = csv.writer(f); w.writerow(["month","tickets"])
    for m in sorted(monthly): w.writerow([m, monthly[m]])

# ---------- keys (trailing 12) ----------
ek = set(exact_key(r) for r in t12)
rk = set(relaxed_key(r) for r in t12)
ck = set(canonical_key(r) for r in t12)
ok = set(opp_key(r) for r in t12)
bbl_cov = round(sum(1 for r in t12 if bbl_key(r))/len(t12), 4)
resp_eq_prop = round(sum(1 for r in t12
    if (r.get("respondent_address_house") or "").strip() == (r.get("violation_location_house") or "").strip()
    and (r.get("respondent_address_zip_code") or "").strip()[:5] == (r.get("violation_location_zip_code") or "").strip()[:5]
    and r.get("respondent_address_house")) / len(t12), 4)
per_prop = Counter(canonical_key(r) for r in t12)
dist = sorted(per_prop.values())
per_prop_stats = {"properties": len(dist), "median": median(dist),
    "p90": dist[int(len(dist)*0.9)], "max": dist[-1],
    "share_1_ticket": round(sum(1 for v in dist if v == 1)/len(dist), 4)}

resp = Counter(norm_respondent(r) for r in t12 if norm_respondent(r))
top25 = resp.most_common(25)
top25_share = round(sum(n for _, n in top25)/len(t12), 4)

# ---------- active candidate pools (full dataset, not just 24mo: pull open items) ----------
print("[3] pulling ALL open/future-hearing AW51/AW52 rows...")
open_rows = get(BASE, {"$select": ",".join(FIELDS),
    "$where": f"charge_1_code in('AW51','AW52') AND (hearing_date >= '{TODAY.isoformat()}' OR compliance_status = 'Penalty Due')",
    "$limit": 100000})
with open(os.path.join(OUT, "raw", "open_pool.json"), "w", encoding="utf-8") as f:
    json.dump(open_rows, f)

S1 = [r for r in open_rows if hdate(r) >= TODAY.isoformat()]                      # future hearing
S2 = [r for r in S1 if (r.get("compliance_status") or "") in ("Penalty Due", "")]  # future hearing, unresolved
cut90 = (TODAY - timedelta(days=90)).isoformat()
S3 = [r for r in open_rows if (r.get("compliance_status") or "") == "Penalty Due"
      and hdate(r) < TODAY.isoformat() and hdate(r) >= cut90]                      # recent past-hearing penalty due

def pool_stats(pool):
    return {"tickets": len(pool),
            "unique_props_canonical": len(set(canonical_key(r) for r in pool)),
            "unique_opportunities": len(set(opp_key(r) for r in pool)),
            "AW51": sum(1 for r in pool if r.get("charge_1_code") == "AW51"),
            "AW52": sum(1 for r in pool if r.get("charge_1_code") == "AW52")}

# hearing runway proxy on S1: hearing_date - today
runway = sorted((datetime.fromisoformat(hdate(r)).date() - TODAY).days for r in S1)
runway_stats = {"median_days": median(runway) if runway else None,
    "p10": runway[int(len(runway)*0.1)] if runway else None,
    "p90": runway[int(len(runway)*0.9)] if runway else None}

# S1 inflow rate: violation dates of S1 by month (how many new future-hearing items arise monthly)
s1_by_vmonth = Counter(vdate(r)[:7] for r in S1)

# ---------- stratified audit sample from S2 ----------
print("[4] building stratified 100-record audit sample...")
random.seed(20260719)
aw51_pool = [r for r in S2 if r.get("charge_1_code") == "AW51"]
aw52_pool = [r for r in S2 if r.get("charge_1_code") == "AW52"]
def strat(pool, n):
    by_boro = defaultdict(list)
    for r in pool: by_boro[(r.get("violation_location_borough") or "?").upper()].append(r)
    total = len(pool); out = []
    for b, lst in sorted(by_boro.items()):
        k = max(1, round(n * len(lst)/total)) if total else 0
        out += random.sample(lst, min(k, len(lst)))
    random.shuffle(out)
    return out[:n]
sample = strat(aw51_pool, 30) + strat(aw52_pool, 70)

# ---------- HPD auto-enrichment on sample ----------
print("[5] HPD registration match on sample (residential multiple dwellings only)...")
def hpd_lookup(r):
    try:
        house = (r.get("violation_location_house") or "").strip()
        boro = (r.get("violation_location_borough") or "").strip().upper()
        street = norm_street(r.get("violation_location_street_name"))
        first_tok = (r.get("violation_location_street_name") or "").strip().upper().split()
        if not house or not first_tok: return None
        cands = get(HPD_REG, {"$where": f"housenumber='{house}' AND upper(boro)='{boro}'", "$limit": 200})
        for c in cands:
            if norm_street(c.get("streetname")) == street:
                return c
    except Exception:
        return None
    return None

def hpd_contacts(regid):
    try:
        cons = get(HPD_CON, {"$where": f"registrationid='{regid}'", "$limit": 50})
        pref = ["HeadOfficer","IndividualOwner","CorporateOwner","Officer","Agent","SiteManager"]
        cons.sort(key=lambda c: pref.index(c.get("type")) if c.get("type") in pref else 99)
        if cons:
            c = cons[0]
            nm = c.get("corporationname") or ((c.get("firstname") or "")+" "+(c.get("lastname") or "")).strip()
            return c.get("type"), nm
    except Exception:
        pass
    return "", ""

hpd_hits = 0
audit_rows = []
for i, r in enumerate(sample):
    reg = hpd_lookup(r)
    ctype, cname = ("","")
    if reg:
        hpd_hits += 1
        ctype, cname = hpd_contacts(reg.get("registrationid"))
    audit_rows.append({
        "n": i+1, "ticket_number": r.get("ticket_number"), "charge": r.get("charge_1_code"),
        "violation_date": vdate(r), "hearing_date": hdate(r),
        "hearing_status": r.get("hearing_status"), "compliance_status": r.get("compliance_status"),
        "penalty_imposed": r.get("penalty_imposed"), "balance_due": r.get("balance_due"),
        "borough": r.get("violation_location_borough"), "house": r.get("violation_location_house"),
        "street": r.get("violation_location_street_name"), "zip": r.get("violation_location_zip_code"),
        "respondent": (r.get("respondent_last_name") or "").strip(),
        "respondent_addr_house_boro_zip": " ".join(filter(None,[r.get("respondent_address_house"),
            r.get("respondent_address_borough"), r.get("respondent_address_zip_code")])),
        "bbl": bbl_key(r) or "",
        "hpd_registered": "Y" if reg else "N",
        "hpd_contact_type": ctype, "hpd_contact_name": cname,
        # manual audit columns (founder fills, per GPT Turn 6 §3.1):
        "distinct_service_event": "", "property_owner_type": "", "incumbent_apparent": "",
        "decision_maker_phone_or_email_found": "", "enrichment_minutes": "",
        "work_type_install_test_filing_unknown": "", "objective_defect_or_duplicate": ""
    })
    if (i+1) % 20 == 0: print(f"    {i+1}/100 enriched, HPD hits so far: {hpd_hits}")

with open(os.path.join(OUT, "audit_sample_100.csv"), "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(audit_rows[0].keys()))
    w.writeheader(); w.writerows(audit_rows)

# ---------- summary ----------
summary = {
    "query_timestamp_utc": QUERY_TS,
    "dataset_rowsUpdatedAt_utc": rows_updated,
    "violation_date_window_full_dataset": {"min": mm.get("mn"), "max": mm.get("mx")},
    "pull_window": {"from": "2024-07-01", "rows_24mo": len(rows), "rows_trailing12_from_2025-07-01": len(t12)},
    "keys_trailing12": {
        "raw_tickets": len(t12),
        "exact_source_keys": len(ek),
        "relaxed_normalized_keys": len(rk),
        "canonical_keys_bbl_else_relaxed": len(ck),
        "bbl_coverage": bbl_cov,
        "opportunity_keys(prop+charge+year)": len(ok),
        "per_property_distribution": per_prop_stats,
        "respondent_addr_equals_property_share": resp_eq_prop,
        "NOTE": "dataset has NO respondent street field — respondent addr = house+boro+zip only; Turn 5's 'mailing coverage 99.8%' overstated; mailable address = violation property address"},
    "respondent_concentration_normalized": {"unique_respondents": len(resp),
        "top25_share_of_tickets": top25_share, "top5": top25[:5]},
    "charge_mix_trailing12": dict(Counter(r.get("charge_1_code") for r in t12)),
    "active_pools_as_of_today": {
        "S1_future_hearing": pool_stats(S1),
        "S2_future_hearing_unresolved": pool_stats(S2),
        "S3_penalty_due_past_hearing_90d": pool_stats(S3),
        "S1_hearing_runway_days_from_today": runway_stats,
        "S1_new_inflow_by_violation_month": dict(sorted(s1_by_vmonth.items()))},
    "audit_sample": {"n": len(audit_rows), "aw51": sum(1 for a in audit_rows if a["charge"]=="AW51"),
        "aw52": sum(1 for a in audit_rows if a["charge"]=="AW52"),
        "hpd_registered_matches": hpd_hits,
        "hpd_match_rate": round(hpd_hits/len(audit_rows), 3)},
}
with open(os.path.join(OUT, "census_summary.json"), "w", encoding="utf-8") as f:
    json.dump(summary, f, indent=2)
print(json.dumps(summary, indent=2))
