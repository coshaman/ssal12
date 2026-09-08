"""CLI for the solver-free exact prescribed-aspect certificate audit."""

from __future__ import annotations

import argparse
from pathlib import Path
import sys

from .lp_certificates import (
    CertificateError,
    audit_certificate_path,
    default_certificate_path,
)


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--certificates", type=Path, help="exact_lp_certificates.json input")
    parser.add_argument("--report", type=Path, help="also write the deterministic report here")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = _parser().parse_args(argv)
    path = args.certificates or default_certificate_path()
    try:
        report = audit_certificate_path(path)
        text = report.text()
        if args.report is not None:
            args.report.parent.mkdir(parents=True, exist_ok=True)
            args.report.write_text(text, encoding="utf-8", newline="\n")
    except (OSError, CertificateError) as error:
        print(f"LP_CERTIFICATE_AUDIT_FAIL: {error}", file=sys.stderr)
        return 1
    print(text, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
