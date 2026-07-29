# Contributing

Use short-lived branches from `main`, conventional project prefixes (`feat:`, `fix:`, `exp:`,
`data:`, `test:`, `docs:`, `refactor:`, `chore:`, or `security:`), and squash merge.

Before changing code, read `AGENTS.md`, `PROJECT_STATE.md`, and any nearer `AGENTS.md`. Keep the
change within its stage-authorized issue and do not mix unrelated cleanup into the same pull
request.

Bootstrap and verify with:

```console
uv sync --frozen
uv run --frozen python scripts/verify.py
```

Every behavior change needs focused tests; every defect fix needs a regression test. Ordinary tests
must remain offline. Live public-source checks must be marked `live` and run separately.

Pull requests must identify the authorizing issue and stage gate, acceptance criteria, commands and
results, privacy impact, schema impact, rollback, and explicit non-goals. Never bypass frozen
artifact or repository-hygiene checks.
