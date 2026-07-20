# Project state

Last updated: 2026-07-20

## Current stage

**Validation / Stage A.** F1 BackflowLeads is the active experiment. The founder's manual audit of
the 100-property v3 sheet remains the current critical path. No Stage B payment evidence has been
recorded in this repository.

Stage B requires at least three qualified firms to pay the $49 pilot price. Stage C requires
delivered opportunities to pass buyer-quality, replacement-rate, fulfillment-time, and support
requirements. Stage D requires at least two buyers to pay the disclosed $99 repeat price.

## Authorized work

Repository documentation, locked development tooling, safe validation-instrument preservation,
synthetic tests, frozen-artifact verification, hygiene checks, read-only CI, and public-source
contract monitoring are authorized.

Customer accounts, authentication, automated outreach, billing code, production fulfillment,
multi-tenant storage, cloud deployment, and customer-facing interfaces are not authorized.

## Operational boundary

The existing Windows scheduled task `ComplianceLeadLoggers` still invokes the original working
directory. Its state, heartbeat, backups, raw exports, and live audit sheet were not copied here.
Operational cutover is Migration B and requires a deliberate pause after the audit or explicit
founder authorization. Until then, instrumentation in this repository is preserved source, not the
production scheduler.

## Frozen evidence

The F1 preregistered analyzer is version `v2-t14`. Its complete SHA-256 is recorded in
`experiments/f1_backflow/preregistered/v2-t14/SHA256SUMS` and verified by the authoritative check.
Any correction requires a new sibling version and an ADR.

## Next gate

Complete the manual audit without exposing partial results, run the frozen analyzer, and review the
resulting redacted aggregate evidence pack. Product implementation remains blocked until the
documented commercial stage gate passes and a scoped implementation issue is approved.
