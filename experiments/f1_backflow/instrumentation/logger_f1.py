"""F1 daily logger — OATH 38n4-tikp, AW51/AW52, 120-day violation window.
Record key = ticket_number. Tracks status/hearing/balance changes.
Latency metrics derivable: first_seen - violation_date, hearing_date - first_seen.
Heartbeat + weekday-rotation backup per GPT Turn 8 §6.
"""
import os, sys
from datetime import datetime, timezone, timedelta
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from logger_common import fetch, run_logger, heartbeat, backup, last_ok_poll

LOGS = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "logs")
os.makedirs(LOGS, exist_ok=True)
BASE = "https://data.cityofnewyork.us/resource/38n4-tikp.json"
TRACKED = ["violation_date", "hearing_date", "hearing_status", "compliance_status",
           "penalty_imposed", "balance_due", "violation_location_borough",
           "violation_location_house", "violation_location_street_name",
           "violation_location_zip_code", "respondent_last_name", "charge_1_code"]

started = datetime.now(timezone.utc).isoformat()
fetched = n = c = t = 0
err = None
try:
    cut = (datetime.now(timezone.utc).date() - timedelta(days=120)).isoformat()
    rows = fetch(BASE, {"$select": "ticket_number," + ",".join(TRACKED),
                        "$where": f"charge_1_code in('AW51','AW52') AND violation_date >= '{cut}'",
                        "$limit": 50000})
    fetched = len(rows)
    prev = last_ok_poll(LOGS, "f1_38n4-tikp")
    n, c, t = run_logger(os.path.join(LOGS, "f1_state.csv"), os.path.join(LOGS, "f1_changes.csv"),
                         rows, lambda r: r.get("ticket_number"), TRACKED, prev_poll=prev)
    backup(LOGS, ["f1_state.csv", "f1_changes.csv"])
except Exception as e:
    err = repr(e)
finally:
    heartbeat(LOGS, "f1_38n4-tikp", started, datetime.now(timezone.utc).isoformat(),
              fetched, n, c, err, "error" if err else "ok")
print(f"[f1] {started} new={n} changed={c} tracked={t} err={err}")
if err:
    sys.exit(1)
