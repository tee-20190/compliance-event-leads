"""Validation-stage command-line entry point."""

from argparse import ArgumentParser
from collections.abc import Sequence
from pathlib import Path
from subprocess import run
from sys import executable

from compliance_leads import __version__


def _verify_frozen() -> int:
    """Delegate frozen-evidence verification to the authoritative script logic."""
    script = Path.cwd() / "scripts" / "verify_frozen.py"
    return run([executable, str(script)], check=False).returncode


def build_parser() -> ArgumentParser:
    """Build the validation-stage CLI parser."""
    parser = ArgumentParser(
        prog="cel",
        description="Compliance Event Leads validation tooling.",
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    subcommands = parser.add_subparsers(dest="command")
    subcommands.add_parser(
        "verify-frozen",
        help="verify preregistered evidence against its SHA256SUMS",
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """Parse arguments and show help until a stage-authorized command exists."""
    parser = build_parser()
    arguments = parser.parse_args(argv)
    if arguments.command == "verify-frozen":
        return _verify_frozen()
    parser.print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
