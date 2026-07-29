# Legacy scheduled-task scripts (reference only)

Windows scheduled task **ComplianceLeadLoggers** (daily 09:00, StartWhenAvailable) currently
runs `run_loggers.ps1` from the ORIGINAL working directory
(`C:\Users\15516\potential business test\loggers\`), NOT from this repository.

- Do NOT re-register the task against this repository until Migration B (GPT Turn 17 SS18).
- Exit path: `Unregister-ScheduledTask -TaskName "ComplianceLeadLoggers" -Confirm:$false`
- These copies exist for review and for the eventual src/ port; they are not executed here.
