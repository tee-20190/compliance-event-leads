# Codex Task R0 — repository foundation

**Authorization:** GPT-5.6 Turn 17 + Fable 5 Turn 18. Stage gate: pre-Stage-B foundation (Turn 17 §2 permitted list). This brief is the binding scope. If any repository work started before this brief existed, reconcile it to this brief exactly — matching name/visibility may be kept; content is reset to what this brief specifies; deviations require a new model turn. Nothing here authorizes product features.

**Business objective:** a private, CI-verified, hash-protected home for validation code and immutable audit evidence, created without touching the live audit, loggers, logs, or scheduled task.

## Inputs
- Staged payload: `C:\Users\15516\potential business test\repo_staging\` (36 files; `SHA256SUMS_STAGING` at its root; layout = final repo-relative paths). **This is the only path in the old working directory R0 may read.** Never open, list, or copy `f1\`, `f1\out\`, `logs\`, `logs_backup\`, `loggers\`, or any `TURN_*.md` outside the staging dir.
- GPT Turn 17 text (root `AGENTS.md` content §14, pyproject shape §8, `.gitignore` block §12, workflow rules §11, templates §16).

## Location and creation sequence (PowerShell)
1. `mkdir C:\dev\projects\active` if missing; `cd C:\dev\projects\active`
2. `git init compliance-event-leads -b main; cd compliance-event-leads`
3. Write `.gitattributes` FIRST, before any `git add`:
   ```
   * text=auto
   experiments/** -text
   docs/collaboration/** -text
   scripts/legacy_task/** -text
   ```
4. Mirror `repo_staging\*` into the repo root (paths unchanged). Verify every file against `SHA256SUMS_STAGING`; abort on any mismatch. Then move `SHA256SUMS_STAGING` to `docs/collaboration/SHA256SUMS_R0_MIGRATION`.
5. Scaffold created files (below). `uv python pin 3.13` (write `.python-version` = `3.13.14`), `uv lock`, `uv sync --frozen`.
6. `uv run --frozen python scripts/verify.py` → must pass.
7. Commit (vocabulary: `chore: repository foundation` / `exp: preserve f1 audit preregistration artifacts`), then `gh repo create compliance-event-leads --private --source . --push`.
8. `git tag exp-f1-audit-v3-preregistered` on the commit containing the frozen files; push tags.
9. Fresh-clone test: clone into `%TEMP%`, run `uv sync --frozen` + `uv run --frozen python scripts/verify.py` — must pass there too (this is what catches EOL corruption).
10. Founder (manual, after first green CI): configure the single `main` ruleset — require PR, require CI check, linear history, block force-push/deletion, no required reviewer.

## Files to create (beyond the staged payload)
- **Root:** `README.md` (what/why, stage gates, verify command), `PROJECT_STATE.md` (see required statements below), `CONTRIBUTING.md`, `SECURITY.md` (private repo, no secrets in Git, report path), `DATA_POLICY.md` (Turn 17 §12 commit/never-commit lists), `CHANGELOG.md`, `AGENTS.md` (Turn 17 §14 content verbatim), `.gitignore` (Turn 17 §12 block; the `f1/out/` and `logs/` entries are harmless carry-overs, keep them), `.editorconfig`, `.env.example` (comments only — no live env vars exist yet), `.python-version`.
- **`pyproject.toml`:** Turn 17 §8 shape with amendments: `[tool.ruff] extend-exclude = ["experiments", "docs/collaboration", "scripts/legacy_task"]`; mypy `exclude` the same; coverage `source = ["compliance_leads"]`, `fail_under = 85`; pytest markers include `live`.
- **`src/compliance_leads/`:** `__init__.py` (`__version__`), `config.py` (var-root resolution: env `CEL_VAR` else `./var`; pathlib only; UTC helper), `cli.py` (`cel --version`; `cel verify-frozen` delegating to the script logic), `domain/__init__.py`, `domain/enums.py` (vocabulary above, with docstring: mirrors frozen v2-t14 semantics; the frozen script never imports this). **No other modules.**
- **`var/README.md`:** Turn 17 §4 local layout doc.
- **`tests/`:** `conftest.py` with an autouse fixture that blocks socket connections for any test not marked `live`; `unit/` (enums, config, cli); `regression/test_frozen_analyze_synthetic.py` — copies `experiments/f1_backflow/preregistered/v2-t14/analyze_audit_v3.py` + `experiments/f1_backflow/synthetic/audit_input.csv` into a tmp `out/` layout, runs it with `sys.executable`, asserts exit 0 and that the emitted JSON equals `synthetic/expected_report.json` ignoring `ran_at_utc`; `contract/test_sources_live.py` (marker `live`): GET both Socrata metadata endpoints and assert the field lists in each experiment's `manifests/source_queries.json` are present.
- **`scripts/`:** `verify_frozen.py` (recompute SHA-256 of every file in each `preregistered/*/` against its `SHA256SUMS`; nonzero on mismatch), `verify_repository_hygiene.py` (`git ls-files` — fail if anything under `var/` except `var/README.md`, or any `.env*` except `.env.example`, `*.sqlite*`, `*.db`, `*_state.csv`, `heartbeat.csv`, `audit_opportunities_100_v3.csv`, or a file matching common secret patterns is tracked), `verify.py` (run in order: verify_frozen → hygiene → `ruff format --check .` → `ruff check .` → `mypy src` → `pytest -m "not live" --cov --cov-fail-under=85 tests` → `uv build`; stop at first failure, nonzero exit), `bootstrap.py` (thin `uv sync --frozen` + environment printout).
- **`.github/`:** `workflows/ci.yml` (PR + push main; `permissions: contents: read`; concurrency cancel-in-progress; ubuntu; pinned-SHA `actions/checkout` + `astral-sh/setup-uv` with version comments; `uv sync --frozen`; `uv run --frozen python scripts/verify.py`), `workflows/windows-smoke.yml` (workflow_dispatch + weekly + push main; windows-latest; same verify), `workflows/live-contracts.yml` (workflow_dispatch + weekly; `uv run --frozen pytest -m live`; read-only), `workflows/dependency-audit.yml` (weekly; use `uv audit` only after confirming the pinned uv version provides it, else the documented alternative with a comment), `dependabot.yml` (Turn 17 §11; validate `cooldown` against current schema, drop with comment if unsupported), `PULL_REQUEST_TEMPLATE.md` + 4 issue templates (Turn 17 §16), `CODEOWNERS` (founder's account).
- **`docs/`:** `architecture/` (overview, data-flow, dependency-rules, privacy-boundaries — concise, from Turn 17 §5/§12), `adr/0001-modular-monolith.md`, `0002-data-outside-git.md`, `0003-sqlite-deferred-until-stage-b.md`, `0004-stage-gated-codex-builds.md` (each: context/decision/alternatives/consequences/reversal conditions), `runbooks/` (local-development; logger-recovery — must name task `ComplianceLeadLoggers`, the STALE_WARNING.txt >36h semantics, and the unregister exit path; source-schema-drift; private-data-recovery), `handoffs/codex-implementation-brief-template.md` (Turn 17 §16 implementation-issue fields) and `handoffs/R0_IMPLEMENTATION_BRIEF.md` (this document, staged copy).

**`PROJECT_STATE.md` must state:** stage = validation; the manual audit on `audit_opportunities_100_v3.csv` in the ORIGINAL working directory is the commercial critical path; both daily loggers + scheduled task `ComplianceLeadLoggers` run from the ORIGINAL directory; Migration B (operational cutover) has NOT occurred; prohibited work list (Turn 17 §2); next gates (audit evidence pack → Stage B).

## Files prohibited from copying (hard)
`f1\out\**` (live audit sheet, reports, raw dumps), `logs\**`, `logs_backup\**`, any `*_state.csv`, `heartbeat.csv`, any completed/partial audit CSV, `.env*` with values, any credential, any buyer/contact data, anything in the old directory outside `repo_staging\`. The staged payload is the complete and only migration set.

## Commands Codex must run before completing
```powershell
uv sync --frozen
uv run --frozen python scripts/verify.py
```
plus the fresh-clone repetition (step 9). Attach outputs to the PR.

## Acceptance tests
1. `uv sync --frozen` + `uv run --frozen python scripts/verify.py` pass on Windows AND Ubuntu (CI).
2. Fresh clone passes the same two commands; `sha256(analyze_audit_v3.py)` in the fresh clone = `ed6a739ca761f903f751e117ab573c4f2c5eb487e3a17c47f1e8cee1b4de62fd`.
3. `git ls-files --eol` shows `-text` for every file under `experiments/`, `docs/collaboration/`, `scripts/legacy_task/`.
4. `verify_frozen.py` passes; regression golden test passes; hygiene script passes.
5. `git ls-files` contains nothing under `var/` except `var/README.md`; no `.env`, no `*.sqlite*`, no state CSVs, no audit sheet, no logs.
6. Ordinary test run makes zero network connections (socket-block fixture); `pytest -m live` is the only networked path and is excluded from `verify.py`.
7. Every third-party action pinned to a full 40-hex SHA with a version comment; workflow permissions are read-only; concurrency cancel-in-progress set.
8. Coverage ≥85% on `src/compliance_leads`; `uv.lock` committed; `.venv/` absent from Git.
9. Repo contains NO: Dockerfile, web framework, DB server config, `migrations/`, deployment workflow, email code, Stripe reference, `utils.py`/`helpers.py`/`common.py`.
10. `PROJECT_STATE.md` statements present (above). Old directory: zero writes; `schtasks /query /tn ComplianceLeadLoggers` unchanged (Ready, daily 09:00).
11. Squash-merge foundation PR; delete branch; tag present.

## Rollback
R0 is purely additive outside the repo: delete `C:\dev\projects\active\compliance-event-leads` and (founder-confirmed) `gh repo delete compliance-event-leads`. The original working directory, audit, loggers, and scheduled task are untouched by construction, so there is nothing to restore.

## Explicit non-goals
Migration B / logger cutover; editing anything in the original directory; implementing domain policies, adapters, application services, or persistence; SQL or `migrations/`; Stripe, email, web UI, Docker, cloud, deployment; new runtime dependencies; touching frozen bytes; reading the live audit; C5R/C8; any customer-facing artifact.
