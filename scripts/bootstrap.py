"""Bootstrap the locked development environment with uv."""

from pathlib import Path
from subprocess import run

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    """Install exactly the dependencies recorded in uv.lock."""
    return run(["uv", "sync", "--frozen"], cwd=ROOT, check=False).returncode


if __name__ == "__main__":
    raise SystemExit(main())
