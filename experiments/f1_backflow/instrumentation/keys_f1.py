"""Property/opportunity key functions — extracted verbatim from census_f1.py (frozen v2, 2026-07-20)
so downstream analysis scripts share one implementation. census_f1.py keeps its own copy to stay
byte-stable with its saved outputs; any future census version should import from here."""
import re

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
    for t in s.split():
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
    b = BORO.get((r.get("violation_location_borough") or "").strip().upper(), "")
    blk = (r.get("violation_location_block_no") or "").strip().lstrip("0")
    lot = (r.get("violation_location_lot_no") or "").strip().lstrip("0")
    if b and blk and lot:
        return f"BBL|{b}|{blk}|{lot}"
    return None

def canonical_key(r):
    return bbl_key(r) or relaxed_key(r)

def opp_key(r):
    yr = (r.get("violation_date") or "")[:4]
    return canonical_key(r) + "|" + (r.get("charge_1_code") or "") + "|" + yr
