"""One-command clean verification and manuscript build.

Usage:
    python3 -I -B revision/reproduce.py --output-dir /absolute/empty/directory
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import platform
import shutil
import subprocess
import sys
from fractions import Fraction
from math import comb
from pathlib import Path

SOURCE_DATE_EPOCH = "1788071164"  # frozen predecessor commit time
BASELINE_HEAD = "9e2527b1336b34498854e2ad5d70fe8e8624de0c"
FROZEN_PATHS = (
    "docs/superpowers/plans/2026-08-30-near-balanced-profiles.md",
    "near_balanced_profiles",
    "near_balanced_profiles_audit_2026-08-30.zip",
)


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def run(command: list[str], *, cwd: Path, env: dict[str, str]) -> subprocess.CompletedProcess[str]:
    result = subprocess.run(
        command,
        cwd=cwd,
        env=env,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        check=False,
    )
    if result.returncode:
        raise RuntimeError(
            f"command failed ({result.returncode}): {' '.join(command)}\n{result.stdout}"
        )
    return result


def require_empty_output(path: Path, repo: Path) -> Path:
    resolved = path.expanduser().resolve()
    try:
        resolved.relative_to(repo)
    except ValueError:
        pass
    else:
        raise ValueError("output directory must be outside the repository")
    if resolved.exists() and any(resolved.iterdir()):
        raise ValueError(f"output directory is not empty: {resolved}")
    resolved.mkdir(parents=True, exist_ok=True)
    return resolved


def validate_audit_contract(result: dict) -> None:
    required_predicates = (
        "all_even_decompositions_match",
        "all_clean_partial_formulas_match",
        "all_core_good_counts_match_formula",
        "all_pattern_domains_exact",
        "all_subset_totals_match",
        "all_balanced_prefix_errors_below_one",
        "all_permutations_valid",
        "geometric_oracle_matches",
    )
    failed_predicates = [
        name for name in required_predicates if result.get(name) is not True
    ]
    expected_cases = [
        (8, 4),
        (16, 2),
        (24, 3),
        (26, 4),
        (34, 4),
        (42, 5),
        (44, 5),
        (45, 5),
    ]
    cases_value = result.get("cases")
    cases = cases_value if isinstance(cases_value, list) else []
    actual_cases = [(case.get("order"), case.get("k")) for case in cases]
    case_failures = []
    if result.get("schema") != 1:
        case_failures.append("schema")
    if not isinstance(cases_value, list) or actual_cases != expected_cases:
        case_failures.append(f"case list {actual_cases}")
    else:
        for case in cases:
            order, k = case["order"], case["k"]
            if case.get("subsets") != comb(order, k):
                case_failures.append(f"subset total at {(order, k)}")
            if case.get("profile_domain_exact") is not True:
                case_failures.append(f"profile domain at {(order, k)}")
            if order % 2 == 0:
                for name in (
                    "classes_equal_direct",
                    "clean_partial_formula_equal",
                    "core_good_formula_equal",
                    "class_pattern_domains_exact",
                    "clean_formula_domain_exact",
                ):
                    if case.get(name) is not True:
                        case_failures.append(f"{name} at {(order, k)}")
                try:
                    prefix_error = Fraction(case["balanced_prefix_max_abs_error"])
                except (KeyError, ValueError, ZeroDivisionError):
                    case_failures.append(f"prefix error at {(order, k)}")
                else:
                    if prefix_error >= 1:
                        case_failures.append(f"prefix bound at {(order, k)}")
    if failed_predicates or case_failures:
        raise RuntimeError(
            "exact audit result contract failed: "
            f"predicates={failed_predicates}, cases={case_failures}"
        )


def check_pdf_text(text_path: Path) -> None:
    text = text_path.read_text(encoding="utf-8")
    required = (
        "Optimal-Order Near-Balanced Permutations at Every Size",
        "The every-order construction",
        "The boundary decomposition",
        "Finite verification",
        "Beniamini",
    )
    missing = [phrase for phrase in required if phrase not in text]
    suspicious = [
        ch
        for ch in text
        if (ord(ch) < 32 and ch not in "\n\r\t\f") or ch == "\ufffd"
    ]
    if missing or suspicious:
        raise RuntimeError(
            f"PDF text check failed; missing={missing}, suspicious_controls={len(suspicious)}"
        )


def revision_source_hashes(repo: Path) -> dict[str, str]:
    paths = sorted(
        path
        for path in (repo / "revision").rglob("*")
        if path.is_file() and "__pycache__" not in path.parts
    )
    return {str(path.relative_to(repo)): sha256(path) for path in paths}


def check_frozen_integrity(repo: Path, env: dict[str, str]) -> str:
    integrity = run(
        [
            "git",
            "diff",
            "--exit-code",
            BASELINE_HEAD,
            "--",
            *FROZEN_PATHS,
        ],
        cwd=repo,
        env=env,
    )
    frozen_status = run(
        [
            "git",
            "status",
            "--porcelain",
            "--untracked-files=all",
            "--",
            *FROZEN_PATHS,
        ],
        cwd=repo,
        env=env,
    )
    if frozen_status.stdout.strip():
        raise RuntimeError(
            "frozen predecessor has tracked or untracked dirt:\n"
            + frozen_status.stdout
        )
    return integrity.stdout


def make_readonly_source_snapshot(repo: Path, output: Path) -> Path:
    snapshot = output / "_source"
    shutil.copytree(
        repo / "revision",
        snapshot / "revision",
        ignore=shutil.ignore_patterns("__pycache__", "*.pyc"),
    )
    paths = sorted(
        snapshot.rglob("*"), key=lambda item: len(item.parts), reverse=True
    )
    for path in paths:
        path.chmod(0o555 if path.is_dir() else 0o444)
    snapshot.chmod(0o555)
    return snapshot


def isolated_python_module(
    snapshot: Path, module: str, arguments: list[str]
) -> list[str]:
    argv = [module, *arguments]
    program = (
        "import runpy,sys;"
        f"sys.path.insert(0,{str(snapshot)!r});"
        f"sys.argv={argv!r};"
        f"runpy.run_module({module!r},run_name='__main__')"
    )
    return [sys.executable, "-I", "-B", "-c", program]


def main() -> None:
    if not sys.flags.isolated:
        raise RuntimeError("run this driver with Python isolated mode: python3 -I -B")
    parser = argparse.ArgumentParser()
    parser.add_argument("--output-dir", type=Path, required=True)
    args = parser.parse_args()

    repo = Path(__file__).resolve().parents[1]
    output = require_empty_output(args.output_dir, repo)
    env = os.environ.copy()
    for inherited in (
        "PYTHONPATH",
        "PYTHONHOME",
        "PYTHONSTARTUP",
        "PYTHONINSPECT",
        "TEXINPUTS",
        "BIBINPUTS",
        "BSTINPUTS",
        "TEXMFHOME",
        "TEXMFCONFIG",
        "TEXMFVAR",
    ):
        env.pop(inherited, None)
    env.update(
        {
            "PYTHONDONTWRITEBYTECODE": "1",
            "PYTHONNOUSERSITE": "1",
            "SOURCE_DATE_EPOCH": SOURCE_DATE_EPOCH,
            "FORCE_SOURCE_DATE": "1",
            "TZ": "UTC",
            "LC_ALL": "C.UTF-8",
        }
    )

    for command in ("latexmk", "pdftotext", "pdfinfo", "pdffonts", "git"):
        if shutil.which(command) is None:
            raise RuntimeError(f"required command is missing: {command}")

    integrity_stdout = check_frozen_integrity(repo, env)
    (output / "frozen-integrity.txt").write_text(
        f"PASS: frozen predecessor paths match {BASELINE_HEAD} and contain no dirt\n"
        + integrity_stdout,
        encoding="utf-8",
    )

    loaded_driver_hash = sha256(Path(__file__).resolve())
    snapshot_root = make_readonly_source_snapshot(repo, output)
    source_before = revision_source_hashes(snapshot_root)
    if source_before.get("revision/reproduce.py") != loaded_driver_hash:
        raise RuntimeError("loaded reproduction driver differs from the source snapshot")
    if revision_source_hashes(repo) != source_before:
        raise RuntimeError("live revision sources changed while creating the source snapshot")

    tests = run(
        isolated_python_module(
            snapshot_root,
            "unittest",
            ["revision.artifact.test_artifact", "-v"],
        ),
        cwd=snapshot_root,
        env=env,
    )
    (output / "tests.txt").write_text(tests.stdout, encoding="utf-8")

    audit = run(
        isolated_python_module(
            snapshot_root,
            "revision.artifact.verify",
            ["--output", str(output / "results.json")],
        ),
        cwd=snapshot_root,
        env=env,
    )
    (output / "audit.txt").write_text(audit.stdout, encoding="utf-8")
    audit_result = json.loads((output / "results.json").read_text(encoding="utf-8"))
    validate_audit_contract(audit_result)

    latex = run(
        [
            "latexmk",
            "-norc",
            "-pdf",
            "-interaction=nonstopmode",
            "-halt-on-error",
            f"-outdir={output}",
            "revision/manuscript.tex",
        ],
        cwd=snapshot_root,
        env=env,
    )
    (output / "latexmk.txt").write_text(latex.stdout, encoding="utf-8")

    log_text = (output / "manuscript.log").read_text(encoding="utf-8", errors="replace")
    forbidden = ("LaTeX Warning", "Overfull \\hbox", "Overfull \\vbox", "undefined references")
    found = [token for token in forbidden if token.lower() in log_text.lower()]
    if found:
        raise RuntimeError(f"LaTeX log contains blocking warnings: {found}")

    pdf = output / "manuscript.pdf"
    text = output / "manuscript.txt"
    run(["pdftotext", str(pdf), str(text)], cwd=repo, env=env)
    check_pdf_text(text)

    pdfinfo = run(["pdfinfo", str(pdf)], cwd=repo, env=env)
    (output / "pdfinfo.txt").write_text(pdfinfo.stdout, encoding="utf-8")
    fonts = run(["pdffonts", str(pdf)], cwd=repo, env=env)
    (output / "pdffonts.txt").write_text(fonts.stdout, encoding="utf-8")
    font_rows = [line for line in fonts.stdout.splitlines()[2:] if line.strip()]
    nonembedded = []
    for line in font_rows:
        flags = [token.lower() for token in line.split() if token.lower() in {"yes", "no"}]
        if not flags or flags[0] != "yes":
            nonembedded.append(line)
    if nonembedded:
        raise RuntimeError(f"PDF contains non-embedded fonts: {nonembedded}")
    if "type 3" in fonts.stdout.lower():
        raise RuntimeError("PDF contains a Type 3 font")

    snapshot_after = revision_source_hashes(snapshot_root)
    live_after = revision_source_hashes(repo)
    if snapshot_after != source_before or live_after != source_before:
        raise RuntimeError(
            "revision sources changed during reproduction: "
            f"snapshot_changed={snapshot_after != source_before}, "
            f"live_changed={live_after != source_before}"
        )
    check_frozen_integrity(repo, env)
    with (output / "frozen-integrity.txt").open("a", encoding="utf-8") as handle:
        handle.write("PASS: frozen predecessor rechecked after all build steps\n")
    products = ("results.json", "manuscript.pdf", "manuscript.txt")
    manifest = {
        "schema": 1,
        "python": platform.python_version(),
        "source_date_epoch": SOURCE_DATE_EPOCH,
        "source_sha256": source_before,
        "product_sha256": {name: sha256(output / name) for name in products},
        "checks": {
            "frozen_predecessor_matches_baseline": True,
            "unit_tests": "PASS",
            "exact_audit": "PASS",
            "latex_warnings": 0,
            "pdf_text": "PASS",
            "fonts_embedded_without_type3": True,
            "sources_unchanged_during_run": True,
            "read_only_source_snapshot": True,
            "frozen_predecessor_rechecked_after_build": True,
            "isolated_python_children": True,
            "driver_isolated_python": True,
            "sanitized_inherited_paths": True,
            "latexmk_rc_disabled": True,
        },
    }
    (output / "manifest.json").write_text(
        json.dumps(manifest, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    print(json.dumps(manifest, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
