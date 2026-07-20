# Logger recovery

## Current foundation state

The active Windows task still points to the original validation working directory. Do not update,
disable, or re-register it during Migration A.

The task is named `ComplianceLeadLoggers`. Its legacy runner writes `STALE_WARNING.txt` when more
than 36 hours have passed without a successful heartbeat and clears the warning after a successful
run restores freshness. The copied files under `scripts/legacy_task/` are evidence/reference only;
do not execute them from this repository before Migration B.

If a run is suspected missing, inspect the original heartbeat and run log without copying them to
Git. A missing day is a missing observation, never a zero count. Preserve the last successful poll
timestamp used for interval censoring.

## Migration B checklist

1. Wait for the audit to finish or schedule a deliberate logging pause.
2. Back up current state outside Git.
3. Copy private runtime state into ignored `var/` paths.
4. Run migrated loggers manually against copies of state.
5. Compare fetched rows, first-seen values, change counts, and heartbeat output.
6. Stop the old task only after comparisons pass.
7. Register and run the new task, then verify its heartbeat.
8. Preserve the old working directory read-only through at least seven successful new runs.

If any comparison differs, leave the old task authoritative and investigate before another cutover
attempt.

The explicit rollback/exit path for a deliberately authorized cutover is:

```powershell
Unregister-ScheduledTask -TaskName "ComplianceLeadLoggers" -Confirm:$false
```

Never run that command during Migration A or ordinary repository development.
