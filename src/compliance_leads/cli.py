"""Validation-stage command-line entry point."""

from argparse import ArgumentParser
from collections.abc import Sequence

from compliance_leads import __version__


def build_parser() -> ArgumentParser:
    """Build the intentionally minimal foundation CLI parser."""
    parser = ArgumentParser(
        prog="cel",
        description="Compliance Event Leads validation tooling.",
    )
    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    """Parse arguments and show help until a stage-authorized command exists."""
    parser = build_parser()
    parser.parse_args(argv)
    parser.print_help()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
