# Logger recovery

## Current foundation state

The active Windows task still points to the original validation working directory. Do not update,
disable, or re-register it during Migration A.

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
