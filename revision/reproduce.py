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
import re
import shutil
import subprocess
import sys
from fractions import Fraction
from itertools import permutations
from math import comb, factorial, isqrt
from pathlib import Path

SOURCE_DATE_EPOCH = "1788071164"  # frozen predecessor commit time
EXPECTED_UNIT_TESTS = 24
BOOTSTRAP_FLAG = "SSAL12_REPRO_BOOTSTRAPPED"
BOOTSTRAP_REPO = "SSAL12_REPRO_REPO"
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


def require_empty_output(path: Path, repo: Path, *, prepared: bool = False) -> Path:
    resolved = path.expanduser().resolve()
    try:
        resolved.relative_to(repo)
    except ValueError:
        pass
    else:
        raise ValueError("output directory must be outside the repository")
    if resolved.exists():
        entries = list(resolved.iterdir())
        allowed = {resolved / "_driver"} if prepared else set()
        if any(entry not in allowed for entry in entries):
            raise ValueError(f"output directory is not empty: {resolved}")
        if prepared and not (resolved / "_driver" / "reproduce.py").is_file():
            raise ValueError("prepared output is missing the executing driver copy")
    resolved.mkdir(parents=True, exist_ok=True)
    return resolved


def expected_shape_payload(order: int) -> dict:
    cells = order // 2
    rows = isqrt(cells)
    columns = cells // rows
    remainder = cells - rows * columns
    partial = [] if remainder == 0 else [
        (j * columns + remainder - 1) // remainder
        for j in range(1, remainder + 1)
    ]
    return {
        "cells": cells,
        "rows": rows,
        "columns": columns,
        "remainder": remainder,
        "partial_columns": partial,
    }


def comb0(n: int, k: int) -> int:
    return 0 if n < 0 or k < 0 or k > n else comb(n, k)


def expected_core_good(order: int, k: int) -> int:
    shape = expected_shape_payload(order)
    rows, columns = shape["rows"], shape["columns"]
    defect_zero = (2**k) * comb0(rows, k) * comb0(columns, k)
    repeated_x = rows * comb0(rows - 1, k - 2) * comb0(columns, k)
    repeated_y = columns * comb0(columns - 1, k - 2) * comb0(rows, k)
    return defect_zero + (2 ** (k - 1)) * (repeated_x + repeated_y)


def expected_profile_keys(k: int) -> set[str]:
    return {
        ",".join(str(value + 1) for value in pattern)
        for pattern in permutations(range(k))
    }


def validate_audit_contract(result: dict) -> None:
    if not isinstance(result, dict):
        raise RuntimeError("exact audit result is not an object")
    required_predicates = (
        "all_even_decompositions_match",
        "all_clean_partial_formulas_match",
        "all_core_good_counts_match_formula",
        "all_pattern_domains_exact",
        "all_subset_totals_match",
        "all_balanced_prefix_errors_below_one",
        "all_square_profile_formulas_match",
        "all_square_formula_domains_and_masses_exact",
        "square_leading_coefficients_match",
        "square_local_leading_formula_matches",
        "square_four_boundary_oscillation_matches",
        "square_four_exact_discrepancy_matches",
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
    cases_are_objects = all(isinstance(case, dict) for case in cases)
    case_ids_are_ints = cases_are_objects and all(
        type(case.get("order")) is int and type(case.get("k")) is int
        for case in cases
    )
    actual_cases = (
        [(case.get("order"), case.get("k")) for case in cases]
        if case_ids_are_ints
        else []
    )
    expected_square_cases = [(2, 2), (3, 3), (4, 4), (4, 5)]
    square_cases_value = result.get("square_formula_cases")
    square_cases = square_cases_value if isinstance(square_cases_value, list) else []
    square_cases_are_objects = all(isinstance(case, dict) for case in square_cases)
    square_case_ids_are_ints = square_cases_are_objects and all(
        type(case.get("side")) is int and type(case.get("k")) is int
        for case in square_cases
    )
    actual_square_cases = (
        [(case.get("side"), case.get("k")) for case in square_cases]
        if square_case_ids_are_ints
        else []
    )
    case_failures = []
    if result.get("schema") != 3:
        case_failures.append("schema")
    if (
        not isinstance(cases_value, list)
        or not case_ids_are_ints
        or actual_cases != expected_cases
    ):
        case_failures.append(f"case list {actual_cases}")
    else:
        for case in cases:
            order, k = case["order"], case["k"]
            if case.get("subsets") != comb(order, k):
                case_failures.append(f"subset total at {(order, k)}")
            if case.get("patterns") != factorial(k):
                case_failures.append(f"pattern total at {(order, k)}")
            expected = Fraction(comb(order, k), factorial(k))
            expected_text = f"{expected.numerator}/{expected.denominator}"
            if case.get("expected_per_pattern") != expected_text:
                case_failures.append(f"expected count at {(order, k)}")
            profile_counts = case.get("profile_counts")
            profile_counts_valid = (
                isinstance(profile_counts, dict)
                and set(profile_counts) == expected_profile_keys(k)
                and all(type(value) is int and value >= 0 for value in profile_counts.values())
            )
            if not profile_counts_valid:
                case_failures.append(f"profile counts at {(order, k)}")
                profile_values = []
            else:
                profile_values = list(profile_counts.values())
                if sum(profile_values) != comb(order, k):
                    case_failures.append(f"profile count mass at {(order, k)}")
            try:
                discrepancy = Fraction(case["discrepancy"])
            except (KeyError, TypeError, ValueError, ZeroDivisionError):
                case_failures.append(f"discrepancy at {(order, k)}")
            else:
                if discrepancy < 0:
                    case_failures.append(f"negative discrepancy at {(order, k)}")
                if profile_values:
                    recomputed_discrepancy = max(
                        abs(Fraction(value) - expected) for value in profile_values
                    )
                    if discrepancy != recomputed_discrepancy:
                        case_failures.append(f"profile discrepancy at {(order, k)}")
            profile_range = case.get("profile_min_max")
            if not (
                isinstance(profile_range, list)
                and len(profile_range) == 2
                and all(isinstance(value, int) for value in profile_range)
                and 0 <= profile_range[0] <= profile_range[1] <= comb(order, k)
            ):
                case_failures.append(f"profile range at {(order, k)}")
            elif profile_values and profile_range != [min(profile_values), max(profile_values)]:
                case_failures.append(f"profile range witness at {(order, k)}")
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
                if case.get("shape") != expected_shape_payload(order):
                    case_failures.append(f"shape at {(order, k)}")
                class_sizes = case.get("class_sizes")
                class_names = {
                    "core_good",
                    "core_bad",
                    "partial_at_least_two",
                    "partial_one_collision",
                    "partial_one_clean",
                }
                if not (
                    isinstance(class_sizes, dict)
                    and set(class_sizes) == class_names
                    and all(
                        isinstance(value, int) and value >= 0
                        for value in class_sizes.values()
                    )
                    and sum(class_sizes.values()) == comb(order, k)
                ):
                    case_failures.append(f"class masses at {(order, k)}")
                core_expected = expected_core_good(order, k)
                if case.get("core_good_expected_per_pattern") != core_expected:
                    case_failures.append(f"core expected at {(order, k)}")
                if case.get("core_good_min_max") != [core_expected, core_expected]:
                    case_failures.append(f"core range at {(order, k)}")
                try:
                    prefix_error = Fraction(case["balanced_prefix_max_abs_error"])
                except (KeyError, TypeError, ValueError, ZeroDivisionError):
                    case_failures.append(f"prefix error at {(order, k)}")
                else:
                    if not 0 <= prefix_error < 1:
                        case_failures.append(f"prefix bound at {(order, k)}")
    if (
        not isinstance(square_cases_value, list)
        or not square_case_ids_are_ints
        or actual_square_cases != expected_square_cases
    ):
        case_failures.append(f"square formula case list {actual_square_cases}")
    else:
        for case in square_cases:
            side, k = case["side"], case["k"]
            order = 2 * side * side
            if case.get("order") != order:
                case_failures.append(f"square order at {(side, k)}")
            if case.get("formula_equals_direct") is not True:
                case_failures.append(f"square formula at {(side, k)}")
            if case.get("formula_domain_exact") is not True:
                case_failures.append(f"square formula domain at {(side, k)}")
            if case.get("formula_mass") != comb(order, k):
                case_failures.append(f"square formula mass at {(side, k)}")
            if case.get("expected_mass") != comb(order, k):
                case_failures.append(f"square expected mass at {(side, k)}")
    expected_leading = {
        "2": "1/2",
        "3": "4/9",
        "4": "5/36",
        "5": "1/40",
        "6": "43/16200",
    }
    if result.get("square_leading_discrepancy") != expected_leading:
        case_failures.append("square leading discrepancy table")
    expected_boundary = {"0": "5/36", "1": "1/6", "2": "1/3"}
    if result.get("square_four_boundary_leading") != expected_boundary:
        case_failures.append("square four boundary leading table")
    if result.get("construction_orders_checked") != [1, 80]:
        case_failures.append("construction order range")
    if result.get("geometric_oracle_orders_checked") != [1, 100]:
        case_failures.append("geometric order range")
    if failed_predicates or case_failures:
        raise RuntimeError(
            "exact audit result contract failed: "
            f"predicates={failed_predicates}, cases={case_failures}"
        )


def check_pdf_text(text_path: Path) -> None:
    text = text_path.read_text(encoding="utf-8")
    required = (
        "Near-Balanced Permutations: Exact Leading Profiles and",
        "The every-order construction",
        "Exact rectangular profiles and square leading terms",
        "Balanced-boundary stability",
        "The boundary decomposition",
        "arithmetic boundary oscillation",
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


def snapshot_is_readonly(snapshot: Path) -> bool:
    return all(not (path.stat().st_mode & 0o222) for path in (snapshot, *snapshot.rglob("*")))


def bootstrap() -> None:
    """Re-execute an immutable byte copy before any scientific work.

    Python may have loaded this outer module just before the repository file
    changes.  The outer process therefore does only one thing: copy the bytes
    currently owned by ``revision/reproduce.py`` and execute that copy.  The
    inner process then requires its exact bytes to match both live and snapshot
    source hashes.
    """

    if not sys.flags.isolated:
        raise RuntimeError("run this driver with Python isolated mode: python3 -I -B")
    parser = argparse.ArgumentParser()
    parser.add_argument("--output-dir", type=Path, required=True)
    args = parser.parse_args()
    repo = Path(__file__).resolve().parents[1]
    output = require_empty_output(args.output_dir, repo)
    driver_dir = output / "_driver"
    driver_dir.mkdir()
    driver_copy = driver_dir / "reproduce.py"
    driver_copy.write_bytes(Path(__file__).resolve().read_bytes())
    driver_copy.chmod(0o444)
    driver_dir.chmod(0o555)
    env = os.environ.copy()
    env[BOOTSTRAP_FLAG] = "1"
    env[BOOTSTRAP_REPO] = str(repo)
    completed = subprocess.run(
        [sys.executable, "-I", "-B", str(driver_copy), *sys.argv[1:]],
        cwd=repo,
        env=env,
        check=False,
    )
    raise SystemExit(completed.returncode)


def main() -> None:
    if not sys.flags.isolated:
        raise RuntimeError("run this driver with Python isolated mode: python3 -I -B")
    if os.environ.get(BOOTSTRAP_FLAG) != "1":
        raise RuntimeError("reproduction driver was not re-executed from its byte copy")
    parser = argparse.ArgumentParser()
    parser.add_argument("--output-dir", type=Path, required=True)
    args = parser.parse_args()

    repo_value = os.environ.get(BOOTSTRAP_REPO)
    if not repo_value:
        raise RuntimeError("bootstrapped repository path is missing")
    repo = Path(repo_value).resolve()
    output = require_empty_output(args.output_dir, repo, prepared=True)
    expected_driver = (output / "_driver" / "reproduce.py").resolve()
    if Path(__file__).resolve() != expected_driver:
        raise RuntimeError("inner reproduction process is not executing its byte copy")
    loaded_driver_hash = sha256(expected_driver)
    live_driver = repo / "revision" / "reproduce.py"
    if sha256(live_driver) != loaded_driver_hash:
        raise RuntimeError("executing reproduction driver differs from live source")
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

    snapshot_root = make_readonly_source_snapshot(repo, output)
    if not snapshot_is_readonly(snapshot_root):
        raise RuntimeError("source snapshot is writable after creation")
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
    test_count_match = re.search(r"Ran (\d+) tests?", tests.stdout)
    if test_count_match is None or int(test_count_match.group(1)) != EXPECTED_UNIT_TESTS:
        observed = test_count_match.group(1) if test_count_match else "missing"
        raise RuntimeError(
            f"unit-test count mismatch: expected {EXPECTED_UNIT_TESTS}, observed {observed}"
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
    if not snapshot_is_readonly(snapshot_root):
        raise RuntimeError("source snapshot permissions changed during reproduction")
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
        "executed_driver_sha256": loaded_driver_hash,
        "source_sha256": source_before,
        "product_sha256": {name: sha256(output / name) for name in products},
        "checks": {
            "frozen_predecessor_matches_baseline": True,
            "unit_tests": "PASS",
            "unit_test_count": EXPECTED_UNIT_TESTS,
            "exact_audit": "PASS",
            "latex_warnings": 0,
            "pdf_text": "PASS",
            "fonts_embedded_without_type3": True,
            "sources_unchanged_during_run": True,
            "read_only_source_snapshot": True,
            "frozen_predecessor_rechecked_after_build": True,
            "isolated_python_children": True,
            "driver_isolated_python": True,
            "driver_bootstrapped_from_byte_copy": True,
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
    if os.environ.get(BOOTSTRAP_FLAG) == "1":
        main()
    else:
        bootstrap()
