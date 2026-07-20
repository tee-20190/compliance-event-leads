"""Verify every immutable F1 preregistration artifact against SHA256SUMS."""

from hashlib import sha256
from pathlib import Path
from re import fullmatch

ROOT = Path(__file__).resolve().parents[1]
FROZEN = ROOT / "experiments" / "f1_backflow" / "preregistered" / "v2-t14"
SUMS = FROZEN / "SHA256SUMS"


def load_expected_hashes() -> dict[str, str]:
    """Parse the strict two-space SHA256SUMS representation."""
    expected: dict[str, str] = {}
    for line_number, line in enumerate(SUMS.read_text(encoding="utf-8").splitlines(), start=1):
        if not line.strip():
            continue
        digest, separator, name = line.partition("  ")
        if separator != "  " or fullmatch(r"[0-9a-f]{64}", digest) is None:
            raise ValueError(f"Invalid SHA256SUMS line {line_number}")
        if Path(name).name != name or name == SUMS.name:
            raise ValueError(f"Unsafe or invalid artifact name on line {line_number}: {name!r}")
        if name in expected:
            raise ValueError(f"Duplicate artifact in SHA256SUMS: {name}")
        expected[name] = digest
    return expected


def verify() -> list[str]:
    """Return mismatch messages; an empty list means the frozen set is exact."""
    errors: list[str] = []
    expected = load_expected_hashes()
    actual_names = {path.name for path in FROZEN.iterdir() if path.is_file() and path != SUMS}
    expected_names = set(expected)
    for name in sorted(expected_names - actual_names):
        errors.append(f"missing frozen artifact: {name}")
    for name in sorted(actual_names - expected_names):
        errors.append(f"unmanifested frozen artifact: {name}")
    for name in sorted(expected_names & actual_names):
        actual = sha256((FROZEN / name).read_bytes()).hexdigest()
        if actual != expected[name]:
            errors.append(f"hash mismatch: {name}: expected {expected[name]}, got {actual}")
    return errors


def main() -> int:
    """Print a concise result and return a shell-friendly exit status."""
    errors = verify()
    if errors:
        print("Frozen artifact verification failed:")
        for error in errors:
            print(f"- {error}")
        return 1
    print(f"Frozen artifact verification passed ({len(load_expected_hashes())} files).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
