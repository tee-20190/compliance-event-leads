"""Rebuild audit sheet per GPT Turn 8 §5 — joins the FROZEN v1 sample (same 100 tickets) against
the saved open_pool artifact to add key columns + property-level charge-family flags, renames/splits
manual columns to GPT's schema. Output: out/audit_sample_100_v2.csv (v1 kept untouched).
"""
import csv, json, os
from keys_f1 import exact_key, relaxed_key, canonical_key, opp_key

HERE = os.path.dirname(os.path.abspath(__file__))
pool = json.load(open(os.path.join(HERE, "out", "raw", "open_pool.json"), encoding="utf-8"))
by_ticket = {r.get("ticket_number"): r for r in pool}

# property-level charge-family flags across the standing future-hearing pool
TODAY = "2026-07-20"
from collections import defaultdict
fam = defaultdict(set)
for r in pool:
    if (r.get("hearing_date") or "")[:10] >= TODAY and (r.get("compliance_status") or "").strip() == "Penalty Due":
        fam[canonical_key(r)].add(r.get("charge_1_code"))

v1 = list(csv.DictReader(open(os.path.join(HERE, "out", "audit_sample_100.csv"), encoding="utf-8")))
out_rows = []
for row in v1:
    src = by_ticket.get(row["ticket_number"], {})
    ck = canonical_key(src) if src else ""
    fams = fam.get(ck, set())
    out_rows.append({
        # identity / source (pre-filled)
        "n": row["n"], "ticket_number": row["ticket_number"], "charge": row["charge"],
        "violation_date": row["violation_date"], "hearing_date": row["hearing_date"],
        "hearing_status": row["hearing_status"], "compliance_status": row["compliance_status"],
        "compliance_status_category": (row["compliance_status"].strip() or "(blank)"),
        "penalty_imposed": row["penalty_imposed"], "balance_due": row["balance_due"],
        "borough": row["borough"], "house": row["house"], "street": row["street"], "zip": row["zip"],
        "respondent": row["respondent"],
        "respondent_addr_house_boro_zip": row["respondent_addr_house_boro_zip"],
        "exact_property_key": exact_key(src) if src else "",
        "relaxed_property_key": relaxed_key(src) if src else "",
        "opportunity_key": opp_key(src) if src else "",
        "aw51_present": "Y" if "AW51" in fams else "N",
        "aw52_present": "Y" if "AW52" in fams else "N",
        "both_charge_families_present": "Y" if {"AW51", "AW52"} <= fams else "N",
        "identified_party_type": ("HPD:" + row["hpd_contact_type"]) if row["hpd_contact_type"] else ("Respondent" if row["respondent"] else ""),
        "identified_party_name": row["hpd_contact_name"] or row["respondent"],
        "hpd_registered": row["hpd_registered"],
        # manual columns (founder fills) — GPT Turn 8 §5 schema
        "distinct_service_event_confidence": "",   # High / Medium / Low
        "property_owner_type": "",
        "generic_phone_found": "", "generic_email_found": "",
        "decision_maker_phone_found": "", "decision_maker_email_found": "",
        "contact_source": "", "contact_confidence": "",  # High / Medium / Low
        "enrichment_seconds": "",
        "likely_incumbent_visible": "",
        "likely_work_type": "",                     # install / test / filing / unknown
        "objective_duplicate_reason": "",
        "commercial_quality_pregrade": "",          # A / B / C founder pre-grade
        "notes": "",
    })

dst = os.path.join(HERE, "out", "audit_sample_100_v2.csv")
with open(dst, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(out_rows[0].keys()))
    w.writeheader(); w.writerows(out_rows)
matched = sum(1 for r in v1 if r["ticket_number"] in by_ticket)
print(f"v2 written: {len(out_rows)} rows, {matched}/100 joined to source artifact -> {dst}")
