"""Bootstrap the locked development environment with uv."""

from pathlib import Path
from subprocess import run

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    """Install locked dependencies and print the selected tool environment."""
    sync = run(["uv", "sync", "--frozen"], cwd=ROOT, check=False)
    if sync.returncode:
        return sync.returncode
    print(f"Repository: {ROOT}")
    uv_version = run(["uv", "--version"], cwd=ROOT, check=False)
    if uv_version.returncode:
        return uv_version.returncode
    python_version = run(
        ["uv", "run", "--frozen", "python", "--version"],
        cwd=ROOT,
        check=False,
    )
    return python_version.returncode


if __name__ == "__main__":
    raise SystemExit(main())
