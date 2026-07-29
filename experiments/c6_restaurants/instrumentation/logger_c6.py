"""C6 daily logger — DOHMH restaurant inspections 43nn-pn8j, 60-day inspection window.
Record key = CAMIS | inspection_date | inspection_type (violation rows aggregated to a code-set).
Latency metric: first_seen - inspection_date.
Heartbeat + weekday-rotation backup per GPT Turn 8 §6.
"""
import os, sys
from datetime import datetime, timezone, timedelta
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from logger_common import fetch, run_logger, heartbeat, backup, last_ok_poll

LOGS = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "logs")
os.makedirs(LOGS, exist_ok=True)
BASE = "https://data.cityofnewyork.us/resource/43nn-pn8j.json"
FIELDS = ["camis", "dba", "boro", "building", "street", "zipcode", "phone", "cuisine_description",
          "inspection_date", "inspection_type", "action", "violation_code", "critical_flag",
          "score", "grade"]
TRACKED = ["inspection_date", "inspection_type", "action", "violation_codes", "critical_count",
           "score", "grade", "dba", "boro", "building", "street", "zipcode", "phone",
           "cuisine_description"]

started = datetime.now(timezone.utc).isoformat()
fetched = n = c = t = 0
err = None
try:
    cut = (datetime.now(timezone.utc).date() - timedelta(days=60)).isoformat()
    rows = fetch(BASE, {"$select": ",".join(FIELDS),
                        "$where": f"inspection_date >= '{cut}'", "$limit": 200000})
    fetched = len(rows)
    agg = {}
    for r in rows:
        k = f"{r.get('camis','')}|{(r.get('inspection_date') or '')[:10]}|{r.get('inspection_type','')}"
        a = agg.setdefault(k, {**r, "_codes": set(), "_critical": 0})
        if r.get("violation_code"):
            a["_codes"].add(r["violation_code"])
        if r.get("critical_flag") == "Critical":
            a["_critical"] += 1
        for f in ("score", "grade", "action"):
            if r.get(f):
                a[f] = r[f]
    records = []
    for k, a in agg.items():
        a["violation_codes"] = ",".join(sorted(a.pop("_codes")))
        a["critical_count"] = str(a.pop("_critical"))
        a["_key"] = k
        records.append(a)
    prev = last_ok_poll(LOGS, "c6_43nn-pn8j")
    n, c, t = run_logger(os.path.join(LOGS, "c6_state.csv"), os.path.join(LOGS, "c6_changes.csv"),
                         records, lambda r: r["_key"], TRACKED, prev_poll=prev)
    backup(LOGS, ["c6_state.csv", "c6_changes.csv"])
except Exception as e:
    err = repr(e)
finally:
    heartbeat(LOGS, "c6_43nn-pn8j", started, datetime.now(timezone.utc).isoformat(),
              fetched, n, c, err, "error" if err else "ok")
print(f"[c6] {started} new={n} changed={c} tracked={t} err={err}")
if err:
    sys.exit(1)
