"""Shared first-seen / status-change logger core. Stdlib only.
State CSV: one row per record key, first_seen/last_seen + tracked fields + hash.
Changes CSV: append-only (key, field, old, new, observed_at).
"""
import csv, json, os, hashlib, urllib.request, urllib.parse
from datetime import datetime, timezone

def last_ok_poll(logs_dir, dataset):
    """run_ended of the most recent successful run for this dataset, else '' (interval-censoring
    per GPT Turn 10 §4: a new record's publication interval is (prev_successful_poll, detected_at])."""
    path = os.path.join(logs_dir, "heartbeat.csv")
    last = ""
    if os.path.exists(path):
        with open(path, newline="", encoding="utf-8") as f:
            for row in csv.DictReader(f):
                if row.get("dataset") == dataset and row.get("exit_status") == "ok":
                    last = row.get("run_ended") or last
    return last

def heartbeat(logs_dir, dataset, started, ended, fetched, new, changed, error, status):
    """One row per run per dataset. Missing days = missing observation, never zero."""
    path = os.path.join(logs_dir, "heartbeat.csv")
    exists = os.path.exists(path)
    with open(path, "a", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=["dataset", "run_started", "run_ended", "rows_fetched",
                                          "new_records", "changed_records", "error", "exit_status"])
        if not exists:
            w.writeheader()
        w.writerow({"dataset": dataset, "run_started": started, "run_ended": ended,
                    "rows_fetched": fetched, "new_records": new, "changed_records": changed,
                    "error": (error or "")[:500], "exit_status": status})

def backup(logs_dir, filenames):
    """7-slot weekday rotation into logs_backup/ (outside the logger working folder)."""
    import shutil
    dst_dir = os.path.join(os.path.dirname(logs_dir), "logs_backup",
                           datetime.now(timezone.utc).strftime("%a"))
    os.makedirs(dst_dir, exist_ok=True)
    for fn in filenames:
        src = os.path.join(logs_dir, fn)
        if os.path.exists(src):
            shutil.copy2(src, os.path.join(dst_dir, fn))

def fetch(url, params):
    u = url + "?" + urllib.parse.urlencode(params)
    req = urllib.request.Request(u, headers={"User-Agent": "compliance-lead-logger/1.0"})
    with urllib.request.urlopen(req, timeout=120) as r:
        return json.loads(r.read().decode("utf-8"))

def run_logger(state_path, changes_path, records, key_fn, tracked_fields, prev_poll=""):
    """records: iterable of dicts. Upserts state, appends changes. Returns (new, changed, total).
    prev_poll: run_ended of the last successful poll — stored on newly detected records so
    publication lag/runway can be interval-censored. Baseline rows (empty prev_poll and the
    day-0 load) are excluded from latency statistics by construction."""
    now = datetime.now(timezone.utc).isoformat()
    state = {}
    if os.path.exists(state_path):
        with open(state_path, newline="", encoding="utf-8") as f:
            for row in csv.DictReader(f):
                state[row["key"]] = row
    new_n = chg_n = 0
    changes = []
    seen_keys = set()
    for rec in records:
        k = key_fn(rec)
        if not k or k in seen_keys:
            continue
        seen_keys.add(k)
        vals = {f: (rec.get(f) or "") for f in tracked_fields}
        h = hashlib.sha256(json.dumps(vals, sort_keys=True).encode()).hexdigest()[:16]
        if k not in state:
            state[k] = {"key": k, "first_seen": now, "last_seen": now, "hash": h,
                        "prev_successful_poll_at": prev_poll,
                        **{f"t_{f}": v for f, v in vals.items()}}
            new_n += 1
        else:
            row = state[k]
            row["last_seen"] = now
            if row.get("hash") != h:
                for f, v in vals.items():
                    old = row.get(f"t_{f}", "")
                    if old != v:
                        changes.append({"key": k, "field": f, "old": old, "new": v, "observed_at": now})
                    row[f"t_{f}"] = v
                row["hash"] = h
                chg_n += 1
    cols = ["key", "first_seen", "last_seen", "prev_successful_poll_at", "hash"] + [f"t_{f}" for f in tracked_fields]
    tmp = state_path + ".tmp"
    with open(tmp, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=cols, extrasaction="ignore")
        w.writeheader()
        for row in state.values():
            w.writerow(row)
    os.replace(tmp, state_path)
    if changes:
        exists = os.path.exists(changes_path)
        with open(changes_path, "a", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=["key", "field", "old", "new", "observed_at"])
            if not exists:
                w.writeheader()
            w.writerows(changes)
    return new_n, chg_n, len(state)
