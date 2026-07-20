"""Copy only allowlisted validation source files from the legacy working directory."""

from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from shutil import copy2

ROOT = Path(__file__).resolve().parents[1]
COPY_MAP = {
    Path("f1/analyze_audit_v3.py"): Path(
        "experiments/f1_backflow/preregistered/v2-t14/analyze_audit_v3.py"
    ),
    Path("f1/OFFER.md"): Path("experiments/f1_backflow/preregistered/v2-t14/OFFER.md"),
    Path("f1/AUDIT_README.md"): Path(
        "experiments/f1_backflow/preregistered/v2-t14/AUDIT_README.md"
    ),
    Path("f1/census_f1.py"): Path("experiments/f1_backflow/instrumentation/census_f1.py"),
    Path("f1/t8_corrections.py"): Path("experiments/f1_backflow/instrumentation/t8_corrections.py"),
    Path("f1/gen_audit_v3.py"): Path("experiments/f1_backflow/instrumentation/gen_audit_v3.py"),
    Path("f1/keys_f1.py"): Path("experiments/f1_backflow/instrumentation/keys_f1.py"),
    Path("loggers/logger_common.py"): Path(
        "experiments/f1_backflow/instrumentation/logger_common.py"
    ),
    Path("loggers/logger_f1.py"): Path("experiments/f1_backflow/instrumentation/logger_f1.py"),
    Path("loggers/logger_c6.py"): Path("experiments/c6_restaurants/instrumentation/logger_c6.py"),
}


def digest(path: Path) -> str:
    """Return a file's complete SHA-256 digest."""
    return sha256(path.read_bytes()).hexdigest()


def build_parser() -> ArgumentParser:
    """Build an explicit, dry-run-by-default migration interface."""
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="legacy validation working directory")
    parser.add_argument(
        "--execute", action="store_true", help="copy allowlisted files; otherwise only print plan"
    )
    return parser


def main() -> int:
    """Plan or execute the fixed allowlist without touching operational data."""
    arguments = build_parser().parse_args()
    source_root = arguments.source.resolve()
    if source_root == ROOT:
        raise SystemExit("source and destination repositories must differ")
    for source_relative, destination_relative in COPY_MAP.items():
        source = source_root / source_relative
        destination = ROOT / destination_relative
        if not source.is_file():
            raise SystemExit(f"missing allowlisted source: {source}")
        print(
            f"{source_relative.as_posix()} -> {destination_relative.as_posix()} [{digest(source)}]"
        )
        if not arguments.execute:
            continue
        if destination.exists() and digest(destination) != digest(source):
            raise SystemExit(f"refusing to overwrite differing destination: {destination}")
        destination.parent.mkdir(parents=True, exist_ok=True)
        if not destination.exists():
            copy2(source, destination)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
