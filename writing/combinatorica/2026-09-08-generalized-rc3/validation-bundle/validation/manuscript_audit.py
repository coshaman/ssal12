"""Command-line wrapper for the finite manuscript agreement audit.

Run from the repository root with::

    PYTHONDONTWRITEBYTECODE=1 python3 -B -m validation.manuscript_audit

A packaged validation source tree may instead contain ``paper/main.tex`` and
``paper/sharp_four.tex``; those exact copies are selected before the live
``writing/combinatorica`` paths. The output is path-independent and includes
SHA-256 hashes of the two audited source byte streams and the exact certificate
JSON.
"""

from __future__ import annotations

import argparse
from pathlib import Path
import sys

from .manuscript_agreement import (
    ManuscriptAgreementError,
    audit_paths,
    default_source_paths,
    format_failure,
)


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--main-source", type=Path, help="exact main.tex input")
    parser.add_argument("--sharp-four-source", type=Path, help="exact sharp_four.tex input")
    parser.add_argument("--report", type=Path, help="also write the deterministic report here")
    parser.add_argument(
        "--no-mutation-checks",
        action="store_true",
        help="skip deliberate in-memory negative checks (not used by packaging)",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    args = _parser().parse_args(argv)
    if (args.main_source is None) != (args.sharp_four_source is None):
        print(
            format_failure(
                ManuscriptAgreementError(
                    "--main-source and --sharp-four-source must be supplied together"
                )
            ),
            file=sys.stderr,
        )
        return 1
    if args.main_source is None:
        main_source, sharp_source = default_source_paths()
    else:
        main_source, sharp_source = args.main_source, args.sharp_four_source
    try:
        report = audit_paths(
            main_source,
            sharp_source,
            run_mutations=not args.no_mutation_checks,
        )
        text = report.text()
        if args.report is not None:
            args.report.parent.mkdir(parents=True, exist_ok=True)
            args.report.write_text(text, encoding="utf-8", newline="\n")
    except (OSError, ManuscriptAgreementError) as error:
        print(format_failure(error), file=sys.stderr)
        return 1
    print(text, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
