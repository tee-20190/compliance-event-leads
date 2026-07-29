# Compliance Event Leads

Private validation and, only after the documented stage gates pass, fulfillment tooling for
compliance-event lead products. The first commercial experiment is **BackflowLeads** (`f1_backflow`);
the second portability instrument is `c6_restaurants`.

This repository is intentionally a single Python modular monolith. It currently contains the
repository foundation, experiment instrumentation, immutable preregistered evidence, synthetic
fixtures, and read-only verification workflows. It does not contain a customer product, production
delivery system, operational database, outreach engine, billing integration, or deployment.

## Start here

1. Read [`PROJECT_STATE.md`](PROJECT_STATE.md) for the current stage and critical path.
2. Read [`DATA_POLICY.md`](DATA_POLICY.md) before handling any source or contact data.
3. Install the pinned Python and dependencies with `uv sync --frozen`.
4. Run `uv run --frozen python scripts/verify.py`.

The future command name is `cel`. At this stage it exposes only package/version information:

```console
uv run --frozen cel --version
```

## Repository boundaries

- `src/compliance_leads/`: maintained reusable code, with domain → application → adapter
  dependency rules.
- `experiments/`: experiment-specific instruments, protocols, manifests, synthetic examples, and
  frozen evidence logic.
- `tests/`: synthetic, redacted, and deliberately tiny public contract fixtures only.
- `var/`: ignored local operational data. Only its README is tracked.
- `docs/adr/`: durable architecture decisions and reversal conditions.

The original Windows loggers remain active in the source working directory. This foundation does
not cut them over; see [`PROJECT_STATE.md`](PROJECT_STATE.md) and the migration runbook.
