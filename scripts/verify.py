"""Run the repository's authoritative, fail-fast verification sequence."""

from pathlib import Path
from subprocess import CalledProcessError, run
from sys import executable

ROOT = Path(__file__).resolve().parents[1]

COMMANDS = (
    (executable, "scripts/verify_frozen.py"),
    (executable, "scripts/verify_repository_hygiene.py"),
    ("ruff", "format", "--check", "."),
    ("ruff", "check", "."),
    ("mypy", "src"),
    (
        "pytest",
        "-m",
        "not live",
        "--cov=compliance_leads",
        "--cov-branch",
        "--cov-report=term-missing",
        "--cov-fail-under=85",
        "tests",
    ),
    ("uv", "build", "--no-sources"),
)


def main() -> int:
    """Run each check in order and stop on the first nonzero exit status."""
    for command in COMMANDS:
        print(f"\n==> {' '.join(command)}", flush=True)
        try:
            run(command, cwd=ROOT, check=True)
        except CalledProcessError as error:
            print(f"FAILED ({error.returncode}): {' '.join(command)}")
            return error.returncode
    print("\nAll repository verification steps passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
