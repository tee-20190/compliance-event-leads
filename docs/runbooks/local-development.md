# Local development

## Prerequisites

- Git.
- `uv` 0.11.29 or a reviewed newer version.
- Network access for first-time environment setup. Ordinary tests remain offline.

## Bootstrap

```console
uv sync --frozen
```

`uv` reads `.python-version` and installs/uses CPython 3.13.14. Do not edit `uv.lock` manually.

## Verify

```console
uv run --frozen python scripts/verify.py
```

The command verifies frozen hashes and repository hygiene, checks formatting and lint, runs strict
type checking, runs all non-live tests with branch coverage, and builds the package.

Run public-source checks only when intended:

```console
RUN_LIVE_TESTS=1 uv run --frozen pytest -m live
```

In PowerShell, use `$env:RUN_LIVE_TESTS = "1"` for the current process, run the command, then remove
the variable.
