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
EXPECTED_UNIT_TESTS = 27
BOOTSTRAP_FLAG = "SSAL12_REPRO_BOOTSTRAPPED"
BOOTSTRAP_REPO = "SSAL12_REPRO_REPO"
BASELINE_HEAD = "9e2527b1336b34498854e2ad5d70fe8e8624de0c"
FROZEN_PATHS = (
    "docs/superpowers/plans/2026-08-30-near-balanced-profiles.md",
    "near_balanced_profiles",
    "near_balanced_profiles_audit_2026-08-30.zip",
)
EXPECTED_PDF_METADATA = {
    "Title": (
        "Every-Order Near-Balanced Permutations: Exact Profiles, Transport, "
        "and Growing Pattern Length"
    ),
    "Author": "Seonghyeon Bak; Jihoon Kim; Geonwoo Kim; Woojun Jeong",
    "Subject": (
        "Explicit permutation pattern discrepancy, exact profiles, and "
        "growing pattern length"
    ),
    "Keywords": (
        "permutation patterns, quasirandom permutations, profile discrepancy, "
        "Erdos-Szekeres permutation"
    ),
}
EXPECTED_PROFILE_HASHES = {
    (8, 4): "3b442afdebdf65b0b4d0de32e690f9207e3741c3447e3608090d1eee0c0b1246",
    (16, 2): "c6f429a006e418bed3f377277d383f698643f73dcf3ca3db73752c89f9c9837f",
    (24, 3): "9dcf2d451839a27e050d2881548fbe78918758e18a2a86c329253337d58e9b01",
    (26, 4): "a97c0b17c84604734d5ebfca4372165b927eb0765206ac331fd383e3764d134d",
    (34, 4): "6925548ee41bab81e25b66443688927bcc2aa41fd41248f6b1ba1449c2d1935d",
    (42, 5): "86fc14faeb3395d599632a9fb9c425f93ddd9b057cdde139bba42debb1681ee7",
    (44, 5): "757711c7665f5ff4f5c52745c0339672063dd3f88944abcea3abf8629e19205b",
    (45, 5): "7ab02406079246f498c27ab679b2b4fe70882328a6fb6cf38b061fee621df51b",
}
EXPECTED_SEMANTIC_FIELD_HASHES = {
    "square_leading_vectors": "5dad74119d34da759e4adfdc5cb673148796dcf63645d39286698eb045f35c7e",
    "rectangular_aspect_vectors": "629fd755beeee8b4f97e63848d0f2bb3861136907c4c3dff188d6e826c59f483",
    "fixed_offset_vectors": "67995e3168a341d3ac40fbc38b98a2f333f9338e4480cf180e73dadf86345f73",
    "critical_kernel_vectors": "06ebb0565a055e66062e80998c3ba94a4bc6759018be43b20fea417c41d6ef0b",
    "factorial_envelopes": "ff490ef28b3c08df8807795da712d27e950701e2d23b46ccdc4ea5ee9db3c88b",
}


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def canonical_json_sha256(value: object) -> str:
    encoded = json.dumps(
        value, sort_keys=True, separators=(",", ":"), ensure_ascii=True
    ).encode("ascii")
    return hashlib.sha256(encoded).hexdigest()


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
        "rectangular_aspect_leading_matches",
        "fixed_offset_limits_match",
        "cubic_bound_coefficients_match",
        "critical_kernel_endpoint_cancellation",
        "factorial_envelopes_valid",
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
    expected_identity_counts = {
        (8, 4): 0,
        (16, 2): 56,
        (24, 3): 280,
        (26, 4): 654,
        (34, 4): 2040,
        (42, 5): 7010,
        (44, 5): 7672,
        (45, 5): 13302,
    }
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
    if result.get("schema") != 4:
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
                identity_key = ",".join(str(value) for value in range(1, k + 1))
                if profile_counts.get(identity_key) != expected_identity_counts[(order, k)]:
                    case_failures.append(f"identity profile fixture at {(order, k)}")
                if canonical_json_sha256(profile_counts) != EXPECTED_PROFILE_HASHES[(order, k)]:
                    case_failures.append(f"full profile fixture at {(order, k)}")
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
    for field in (
        "square_leading_vectors",
        "rectangular_aspect_vectors",
        "fixed_offset_vectors",
        "critical_kernel_vectors",
    ):
        value = result.get(field)
        if not isinstance(value, dict) or not value:
            case_failures.append(field)
    literal_vector_fixtures = (
        ("square_leading_vectors", "4", "1,2,3,4", "-5/36"),
        ("rectangular_aspect_vectors", "1/2", "1,2,3,4", "-1/72"),
        ("rectangular_aspect_vectors", "1/1", "1,2,3,4", "-5/288"),
        ("rectangular_aspect_vectors", "2/1", "1,2,3,4", "-1/72"),
        ("fixed_offset_vectors", "0,0", "1,2,3,4", "-5/36"),
        ("fixed_offset_vectors", "0,1", "1,2,3,4", "1/36"),
        ("fixed_offset_vectors", "1,0", "1,2,3,4", "7/36"),
        ("critical_kernel_vectors", "4,5,2,5,1", "1,2", "-32/1"),
        ("critical_kernel_vectors", "4,5,2,5,1", "2,1", "32/1"),
        ("critical_kernel_vectors", "4,5,2,5,5", "1,2", "32/1"),
        ("critical_kernel_vectors", "4,5,2,5,5", "2,1", "-32/1"),
    )
    for field, outer_key, pattern_key, expected_value in literal_vector_fixtures:
        outer = result.get(field)
        inner = outer.get(outer_key) if isinstance(outer, dict) else None
        if not isinstance(inner, dict) or inner.get(pattern_key) != expected_value:
            case_failures.append(
                f"literal vector fixture {field}:{outer_key}:{pattern_key}"
            )
    envelope_value = result.get("factorial_envelopes")
    expected_envelopes = [
        {
            "rows": 2,
            "columns": 2,
            "k": 2,
            "profile": 36,
            "defect": 16,
            "multi_boundary_2": 6,
        },
        {
            "rows": 3,
            "columns": 3,
            "k": 3,
            "profile": 800,
            "defect": 696,
            "multi_boundary_2": 112,
        },
        {
            "rows": 4,
            "columns": 4,
            "k": 4,
            "profile": 19600,
            "defect": 19200,
            "multi_boundary_2": 2529,
        },
    ]
    if envelope_value != expected_envelopes:
        case_failures.append("factorial_envelopes")
    for field, expected_hash in EXPECTED_SEMANTIC_FIELD_HASHES.items():
        if canonical_json_sha256(result.get(field)) != expected_hash:
            case_failures.append(f"full semantic fixture {field}")
    if result.get("construction_orders_checked") != [1, 80]:
        case_failures.append("construction order range")
    if result.get("geometric_oracle_orders_checked") != [1, 100]:
        case_failures.append("geometric order range")
    if failed_predicates or case_failures:
        raise RuntimeError(
            "exact audit result contract failed: "
            f"predicates={failed_predicates}, cases={case_failures}"
        )


def validate_unit_test_output(stdout: str) -> None:
    ran = re.search(r"^Ran (\d+) tests? in ", stdout, flags=re.M)
    if ran is None or int(ran.group(1)) != EXPECTED_UNIT_TESTS:
        observed = ran.group(1) if ran else "missing"
        raise RuntimeError(
            f"unit-test count mismatch: expected {EXPECTED_UNIT_TESTS}, observed {observed}"
        )
    if re.search(r"\bskipped\s*=", stdout, flags=re.I):
        raise RuntimeError("unit tests were skipped")
    if re.search(r"expected failures|unexpected successes", stdout, flags=re.I):
        raise RuntimeError(
            "unit tests reported expected failures or unexpected successes"
        )
    if re.search(r"^FAILED\b", stdout, flags=re.M):
        raise RuntimeError("unit tests failed")
    if not re.search(r"^OK\s*$", stdout, flags=re.M):
        raise RuntimeError("unit tests did not report a clean OK")


def check_pdf_text(text_path: Path) -> None:
    text = text_path.read_text(encoding="utf-8")
    required = (
        "Every-Order Near-Balanced Permutations:",
        "The every-order construction",
        "Exact rectangular profiles and square leading terms",
        "An independent alternating one-sheet family",
        "Critical perturbation transfer",
        "Transport beyond the critical scale",
        "complementary all-order estimate",
        "The boundary decomposition",
        "The high-pattern-length transition and two obstructions",
        "nonnegative fixed-offset limits",
        "Conclusion and finite verification",
        "Seonghyeon Bak",
        "Jihoon Kim",
        "Geonwoo Kim",
        "Woojun Jeong",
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


def validate_latex_log(log_text: str) -> None:
    blocking_patterns = {
        "LaTeX warning": r"\bLaTeX(?: Font)? Warning:",
        "package warning": r"\bPackage\s+\S+\s+Warning:",
        "class warning": r"\bClass\s+\S+\s+Warning:",
        "pdfTeX warning": r"\bpdfTeX warning",
        "overfull box": r"\bOverfull \\[hv]box",
        "underfull box": r"\bUnderfull \\[hv]box",
        "undefined reference or citation": (
            r"undefined references|Reference .+ undefined|Citation .+ undefined"
        ),
    }
    found = [
        label
        for label, pattern in blocking_patterns.items()
        if re.search(pattern, log_text, flags=re.I)
    ]
    if found:
        raise RuntimeError(f"LaTeX log contains blocking warnings: {found}")


def validate_pdf_metadata(pdfinfo_text: str) -> None:
    observed: dict[str, str] = {}
    for line in pdfinfo_text.splitlines():
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        observed[key.strip()] = value.strip()
    mismatches = {
        key: {"expected": expected, "observed": observed.get(key)}
        for key, expected in EXPECTED_PDF_METADATA.items()
        if observed.get(key) != expected
    }
    if mismatches:
        raise RuntimeError(f"PDF metadata mismatch: {mismatches}")


def revision_source_hashes(repo: Path) -> dict[str, str]:
    paths = sorted(
        path
        for path in (repo / "revision").rglob("*")
        if path.is_file() and "__pycache__" not in path.parts
    )
    return {str(path.relative_to(repo)): sha256(path) for path in paths}


def check_frozen_integrity(repo: Path, env: dict[str, str]) -> str:
    """Compare frozen filesystem bytes directly with the baseline Git tree.

    This deliberately avoids ``git diff`` and ``git status`` because index
    flags such as ``skip-worktree`` or ``assume-unchanged`` can hide working
    tree mutations from those commands.
    """

    tree = run(
        [
            "git",
            "ls-tree",
            "-r",
            "--full-tree",
            BASELINE_HEAD,
            "--",
            *FROZEN_PATHS,
        ],
        cwd=repo,
        env=env,
    )
    expected: dict[str, tuple[str, str]] = {}
    for line in tree.stdout.splitlines():
        metadata, path = line.split("\t", 1)
        mode, object_type, object_id = metadata.split()
        if object_type != "blob":
            raise RuntimeError(
                f"unsupported frozen baseline entry {path}: {object_type}"
            )
        expected[path] = (mode, object_id)
    if not expected:
        raise RuntimeError("frozen baseline tree resolved to no files")

    observed: set[str] = set()
    for frozen in FROZEN_PATHS:
        root = repo / frozen
        if root.is_symlink() or root.is_file():
            observed.add(frozen)
        elif root.is_dir():
            observed.update(
                path.relative_to(repo).as_posix()
                for path in root.rglob("*")
                if path.is_file() or path.is_symlink()
            )

    missing = sorted(set(expected) - observed)
    extra = sorted(observed - set(expected))
    if missing or extra:
        raise RuntimeError(
            "frozen predecessor filesystem differs from baseline tree; "
            f"missing={missing}, extra={extra}"
        )

    failures: list[str] = []
    for relative, (baseline_mode, baseline_object_id) in sorted(expected.items()):
        current = repo / relative
        if current.is_symlink():
            failures.append(f"{relative}: symbolic link is not allowed")
            continue
        if not current.is_file():
            failures.append(f"{relative}: not a regular file")
            continue
        current_mode = "100755" if current.stat().st_mode & 0o111 else "100644"
        if baseline_mode not in {"100644", "100755"}:
            failures.append(
                f"{relative}: unsupported baseline mode {baseline_mode}"
            )
            continue
        if current_mode != baseline_mode:
            failures.append(
                f"{relative}: mode {current_mode} != baseline {baseline_mode}"
            )
        current_object_id = run(
            ["git", "hash-object", "--no-filters", "--", relative],
            cwd=repo,
            env=env,
        ).stdout.strip()
        if current_object_id != baseline_object_id:
            failures.append(
                f"{relative}: blob {current_object_id} != baseline "
                f"{baseline_object_id}"
            )
    if failures:
        raise RuntimeError(
            "frozen predecessor content mismatch:\n" + "\n".join(failures)
        )

    return (
        "PASS: frozen predecessor filesystem directly matches "
        f"{BASELINE_HEAD} across {len(expected)} files and contains no extras\n"
    )


def make_readonly_source_snapshot(repo: Path, output: Path) -> Path:
    source = repo / "revision"
    symlinks = ["revision"] if source.is_symlink() else []
    symlinks.extend(
        str(path.relative_to(repo)) for path in source.rglob("*") if path.is_symlink()
    )
    if symlinks:
        raise RuntimeError(f"revision source tree contains symbolic links: {symlinks}")
    snapshot = output / "_source"
    shutil.copytree(
        source,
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


def validate_latex_recorder_text(
    fls_text: str, snapshot_root: Path, output: Path
) -> None:
    """Reject recorded TeX inputs outside the snapshot, output, and system trees."""

    allowed_roots = (
        snapshot_root.resolve(),
        output.resolve(),
        Path("/usr/share/texlive").resolve(),
        Path("/usr/share/texmf").resolve(),
        Path("/etc/texmf").resolve(),
        Path("/var/lib/texmf").resolve(),
    )
    fls_lines = fls_text.splitlines()
    working_directories = [
        Path(line[4:]) for line in fls_lines if line.startswith("PWD ")
    ]
    if len(working_directories) != 1 or not working_directories[0].is_absolute():
        raise RuntimeError(f"LaTeX recorder has invalid working directory: {working_directories}")
    fls_working_directory = working_directories[0].resolve()
    if fls_working_directory != snapshot_root.resolve():
        raise RuntimeError(
            f"LaTeX recorder used unexpected working directory: {fls_working_directory}"
        )
    outside_inputs = []
    for line in fls_lines:
        if not line.startswith("INPUT "):
            continue
        candidate = Path(line[6:])
        resolved = (
            candidate.resolve()
            if candidate.is_absolute()
            else (fls_working_directory / candidate).resolve()
        )
        if not any(resolved == root or root in resolved.parents for root in allowed_roots):
            outside_inputs.append(str(resolved))
    if outside_inputs:
        raise RuntimeError(f"LaTeX loaded nonisolated inputs: {sorted(set(outside_inputs))}")


def validate_latex_recorder_inputs(
    fls: Path, snapshot_root: Path, output: Path
) -> None:
    if not fls.is_file():
        raise RuntimeError("LaTeX recorder file is missing")
    validate_latex_recorder_text(
        fls.read_text(encoding="utf-8", errors="replace"), snapshot_root, output
    )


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
    env = {
        "PATH": "/usr/local/bin:/usr/bin:/bin",
        "LC_ALL": "C.UTF-8",
        "PYTHONDONTWRITEBYTECODE": "1",
        "PYTHONNOUSERSITE": "1",
        BOOTSTRAP_FLAG: "1",
        BOOTSTRAP_REPO: str(repo),
    }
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
    env = {
        "PYTHONDONTWRITEBYTECODE": "1",
        "PYTHONNOUSERSITE": "1",
        "SOURCE_DATE_EPOCH": SOURCE_DATE_EPOCH,
        "FORCE_SOURCE_DATE": "1",
        "TZ": "UTC",
        "LC_ALL": "C.UTF-8",
        "PATH": "/usr/local/bin:/usr/bin:/bin",
        "GIT_CONFIG_NOSYSTEM": "1",
        "GIT_CONFIG_GLOBAL": os.devnull,
    }
    tool_home = output / "_tool-home"
    for directory in (
        tool_home,
        tool_home / "texmf",
        tool_home / "texmf-config",
        tool_home / "texmf-var",
        tool_home / "xdg-config",
        tool_home / "xdg-cache",
    ):
        directory.mkdir()
    env.update(
        {
            "HOME": str(tool_home),
            "TEXMFHOME": str(tool_home / "texmf"),
            "TEXMFCONFIG": str(tool_home / "texmf-config"),
            "TEXMFVAR": str(tool_home / "texmf-var"),
            "XDG_CONFIG_HOME": str(tool_home / "xdg-config"),
            "XDG_CACHE_HOME": str(tool_home / "xdg-cache"),
        }
    )

    tool_paths: dict[str, str] = {}
    for command in (
        "latexmk",
        "pdflatex",
        "pdftotext",
        "pdfinfo",
        "pdffonts",
        "git",
    ):
        resolved = shutil.which(command, path=env.get("PATH"))
        if resolved is None:
            raise RuntimeError(f"required command is missing: {command}")
        tool_paths[command] = str(Path(resolved).resolve())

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
    validate_unit_test_output(tests.stdout)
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

    consolidation = run(
        isolated_python_module(
            snapshot_root,
            "revision.artifact.consolidation_verify",
            [],
        ),
        cwd=snapshot_root,
        env=env,
    )
    consolidation_result = json.loads(consolidation.stdout)
    expected_consolidation_checks = {
        "controller_envelope": 10996,
        "mechanical_earthmover": 125249,
        "packet_adjacent_swap": 97,
        "packet_support_interpolation": 256,
        "selector_transport": 63,
        "serpentine_defect_one": 3,
        "square_obstruction_formula": 4,
    }
    if (
        consolidation_result.get("status") != "PASS"
        or consolidation_result.get("checks") != expected_consolidation_checks
    ):
        raise RuntimeError(
            "consolidation verification contract mismatch: "
            f"{consolidation_result!r}"
        )
    (output / "consolidation-audit.json").write_text(
        json.dumps(consolidation_result, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )

    latex = run(
        [
            tool_paths["latexmk"],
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
    validate_latex_log(log_text)

    pdf = output / "manuscript.pdf"
    text = output / "manuscript.txt"
    run([tool_paths["pdftotext"], str(pdf), str(text)], cwd=repo, env=env)
    check_pdf_text(text)

    pdfinfo = run([tool_paths["pdfinfo"], str(pdf)], cwd=repo, env=env)
    validate_pdf_metadata(pdfinfo.stdout)
    (output / "pdfinfo.txt").write_text(pdfinfo.stdout, encoding="utf-8")
    fonts = run([tool_paths["pdffonts"], str(pdf)], cwd=repo, env=env)
    (output / "pdffonts.txt").write_text(fonts.stdout, encoding="utf-8")
    fls = output / "manuscript.fls"
    validate_latex_recorder_inputs(fls, snapshot_root, output)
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
    products = (
        "results.json",
        "consolidation-audit.json",
        "manuscript.pdf",
        "manuscript.txt",
    )
    manifest = {
        "schema": 1,
        "python": platform.python_version(),
        "source_date_epoch": SOURCE_DATE_EPOCH,
        "executed_driver_sha256": loaded_driver_hash,
        "tool_paths": tool_paths,
        "tool_sha256": {
            name: sha256(Path(path)) for name, path in tool_paths.items()
        },
        "python_executable": str(Path(sys.executable).resolve()),
        "python_executable_sha256": sha256(Path(sys.executable).resolve()),
        "source_sha256": source_before,
        "product_sha256": {name: sha256(output / name) for name in products},
        "checks": {
            "frozen_predecessor_matches_baseline": True,
            "unit_tests": "PASS",
            "unit_test_count": EXPECTED_UNIT_TESTS,
            "exact_audit": "PASS",
            "latex_warnings": 0,
            "pdf_text": "PASS",
            "pdf_metadata": "PASS",
            "fonts_embedded_without_type3": True,
            "sources_unchanged_during_run": True,
            "read_only_source_snapshot": True,
            "frozen_predecessor_rechecked_after_build": True,
            "isolated_python_children": True,
            "driver_isolated_python": True,
            "driver_bootstrapped_from_byte_copy": True,
            "sanitized_inherited_paths": True,
            "environment_built_from_allowlist": True,
            "isolated_tool_home": True,
            "git_config_sanitized": True,
            "latex_recorder_input_roots_checked": True,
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
