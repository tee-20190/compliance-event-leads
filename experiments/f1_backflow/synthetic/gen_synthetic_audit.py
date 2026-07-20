"""Deterministic generator for the fully synthetic audit fixture (seed 20260720).
Regenerates audit_input.csv from the frozen schema. No real properties, respondents,
contacts, or tickets appear here. Rerunning must be byte-stable."""
import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCHEMA = HERE.parent / "preregistered" / "v2-t14" / "audit_schema.csv"
OUT = HERE / "audit_input.csv"
BOROS = ["1", "2", "3", "4", "5"]


def make_row(cols: list[str], i: int) -> dict[str, str]:
    fam = "AW51" if i <= 50 else "AW52"
    r = {c: "" for c in cols}
    boro = BOROS[i % 5]
    r.update({
        "n": str(i), "charge_family": fam,
        "property_key": f"{boro}|{100 + i}|SYNTHETIC AVE|1000{i % 10}",
        "source_ticket_count": "1", "source_ticket_numbers": f"9000000{i:03d}",
        "earliest_violation_date": "2026-05-01", "latest_violation_date": "2026-05-01",
        "earliest_hearing_date": "2026-09-01", "latest_hearing_date": "2026-09-01",
        "hearing_status_set": "NEW ISSUANCE", "latest_hearing_status": "NEW ISSUANCE",
        "compliance_status_set": "Penalty Due", "total_penalty_imposed": "500.0",
        "total_balance_due": "500.0", "respondent_name_set": f"TESTCO {i} LLC",
        "property_address": f"{100 + i} SYNTHETIC AVE", "borough": boro,
        "multiple_active_hearings": "N", "multiple_violation_cycles": "N",
        "passes_balance_gt0": "Y", "passes_status_allowlist": "Y",
        "hpd_registered": "Y" if i % 3 == 0 else "N",
        "identified_party_type": "HeadOfficer" if i % 3 == 0 else "",
        "identified_party_name": f"SYN OFFICER {i}" if i % 3 == 0 else "",
    })
    data_fail = i % 13 == 0
    r["passes_hearing_ge_14d"] = "N" if data_fail else "Y"
    r["passes_all_data_filters"] = "N" if data_fail else "Y"
    r["aggregate_record_complexity"] = ("High" if i in (40, 90)
                                        else "Low (auto — single ticket, single cycle)")
    r["distinct_service_event_confidence"] = "Low" if i in (41, 92) else "High"
    r["deliver_as_one_property_lead"] = "N" if i == 42 else "Y"
    r["reason_not_deliverable"] = "unclear record (synthetic)" if i == 42 else ""
    r["generic_phone_found"], r["generic_email_found"] = "Y", "N"
    r["likely_incumbent_visible"] = "Y" if 51 <= i <= 60 else "unknown"
    r["likely_work_type"] = "test"
    r["property_owner_type"] = "LLC landlord (synthetic)"
    r["commercial_quality_pregrade"] = "C" if i <= 5 else "B"
    r["notes"] = "synthetic defect: penalty already paid" if i <= 5 else ""
    r["objective_duplicate_reason"] = "synthetic duplicate of row 60" if i == 51 else ""
    found = (i <= 30) if fam == "AW51" else (51 <= i <= 85)
    if found:
        r["decision_maker_phone_found"] = "Y" if fam == "AW51" else "N"
        r["decision_maker_email_found"] = "N" if fam == "AW51" else "Y"
        r["contact_confidence"] = "High" if fam == "AW51" else "Medium"
        r["contact_role"] = "owner" if fam == "AW51" else "property_manager"
        r["contact_source"] = "synthetic"
        r["enrichment_seconds"] = "60" if fam == "AW51" else "150"
    else:
        r["decision_maker_phone_found"] = r["decision_maker_email_found"] = "N"
        r["enrichment_seconds"] = "300"
    return r


def main() -> None:
    cols = SCHEMA.read_text(encoding="utf-8").strip().split(",")
    with OUT.open("w", encoding="utf-8", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=cols)
        w.writeheader()
        for i in range(1, 101):
            w.writerow(make_row(cols, i))
    print(f"wrote {OUT}")


if __name__ == "__main__":
    main()
