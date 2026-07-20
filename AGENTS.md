# Project instructions

## Current stage

This repository is in validation stage. F1 BackflowLeads is the active experiment. No
customer-facing product or production deployment is authorized before the documented stage gates
pass.

Read `PROJECT_STATE.md` before making changes.

## Authoritative commands

Bootstrap:

    uv sync --frozen

Verify:

    uv run --frozen python scripts/verify.py

Live contract tests:

    uv run --frozen pytest -m live

## Architecture rules

- Reusable code belongs under `src/compliance_leads`.
- Domain code must not import adapters, databases, HTTP clients, or UI code.
- External source field names must be translated at adapter boundaries.
- Use `pathlib` for filesystem paths.
- Use timezone-aware UTC timestamps.
- Make ingest and polling idempotent.
- Preserve raw source identifiers and payload hashes.
- Do not create microservices, web apps, Docker files, or cloud infrastructure without an issue
  explicitly authorizing the relevant stage.

## Frozen evidence

- Never edit `experiments/f1_backflow/preregistered`.
- Run `scripts/verify_frozen.py` after repository-wide operations.
- Corrections require a new versioned directory and ADR.

## Private data

- Never commit `var/`, logs, source dumps, contacts, buyer data, payment data, credentials,
  completed audit sheets, or suppression lists.
- Tests must use synthetic or redacted fixtures.
- Do not print phone numbers, emails, credentials, or buyer identities in logs.

## Testing

- Every behavior change requires tests.
- Every fixed defect requires a regression test.
- Ordinary tests must not contact live external services.
- Live tests must use the `live` marker.
- Run the full verify command before completing work.

## Pull requests

PRs must state:

- Linked issue.
- Stage gate authorizing the work.
- What changed.
- Acceptance tests.
- Commands run and results.
- Data/privacy impact.
- Migration or rollback requirements.
- Explicit non-goals.
