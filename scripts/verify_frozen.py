"""Verify every immutable preregistration directory against its SHA256SUMS."""

from hashlib import sha256
from pathlib import Path
from re import fullmatch

ROOT = Path(__file__).resolve().parents[1]
EXPERIMENTS = ROOT / "experiments"


def preregistration_directories() -> tuple[Path, ...]:
    """Return every versioned directory that declares a SHA256SUMS file."""
    return tuple(sorted(path.parent for path in EXPERIMENTS.glob("*/preregistered/*/SHA256SUMS")))


def load_expected_hashes(sums: Path) -> dict[str, str]:
    """Parse the strict two-space SHA256SUMS representation."""
    expected: dict[str, str] = {}
    for line_number, line in enumerate(sums.read_text(encoding="utf-8").splitlines(), start=1):
        if not line.strip():
            continue
        digest, separator, name = line.partition("  ")
        if separator != "  " or fullmatch(r"[0-9a-f]{64}", digest) is None:
            raise ValueError(f"Invalid SHA256SUMS line {line_number}")
        if Path(name).name != name or name == sums.name:
            raise ValueError(f"Unsafe or invalid artifact name on line {line_number}: {name!r}")
        if name in expected:
            raise ValueError(f"Duplicate artifact in SHA256SUMS: {name}")
        expected[name] = digest
    return expected


def verify_directory(frozen: Path) -> list[str]:
    """Return mismatch messages for one frozen version directory."""
    errors: list[str] = []
    sums = frozen / "SHA256SUMS"
    expected = load_expected_hashes(sums)
    actual_names = {path.name for path in frozen.iterdir() if path.is_file() and path != sums}
    expected_names = set(expected)
    for name in sorted(expected_names - actual_names):
        errors.append(f"missing frozen artifact: {frozen.relative_to(ROOT) / name}")
    for name in sorted(actual_names - expected_names):
        errors.append(f"unmanifested frozen artifact: {frozen.relative_to(ROOT) / name}")
    for name in sorted(expected_names & actual_names):
        actual = sha256((frozen / name).read_bytes()).hexdigest()
        if actual != expected[name]:
            errors.append(
                f"hash mismatch: {frozen.relative_to(ROOT) / name}: "
                f"expected {expected[name]}, got {actual}"
            )
    return errors


def verify() -> list[str]:
    """Return all mismatches; an empty list means every frozen set is exact."""
    directories = preregistration_directories()
    if not directories:
        return ["no preregistration SHA256SUMS files found"]
    return [error for directory in directories for error in verify_directory(directory)]


def main() -> int:
    """Print a concise result and return a shell-friendly exit status."""
    errors = verify()
    if errors:
        print("Frozen artifact verification failed:")
        for error in errors:
            print(f"- {error}")
        return 1
    directories = preregistration_directories()
    total_files = sum(
        len(load_expected_hashes(directory / "SHA256SUMS")) for directory in directories
    )
    print(
        f"Frozen artifact verification passed "
        f"({total_files} files across {len(directories)} preregistration set(s))."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
