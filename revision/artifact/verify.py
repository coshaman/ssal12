"""Generate deterministic exact-arithmetic evidence for the successor theorem."""

from __future__ import annotations

import argparse
import json
import platform
from fractions import Fraction
from math import comb, factorial
from pathlib import Path

from revision.artifact.construction import even_shape, permutation
from revision.artifact.oracle import geometric_oracle
from revision.artifact.profiles import (
    all_patterns,
    balanced_prefix_errors,
    classify_even_subsets,
    clean_partial_formula,
    direct_profile,
    exact_discrepancy,
    merge_profiles,
)

REQUIRED_PREDICATES = (
    "all_even_decompositions_match",
    "all_clean_partial_formulas_match",
    "all_core_good_counts_match_formula",
    "all_pattern_domains_exact",
    "all_subset_totals_match",
    "all_balanced_prefix_errors_below_one",
    "all_permutations_valid",
    "geometric_oracle_matches",
)
EXPECTED_CASES = (
    (8, 4),
    (16, 2),
    (24, 3),
    (26, 4),
    (34, 4),
    (42, 5),
    (44, 5),
    (45, 5),
)


def _fraction(value: Fraction) -> str:
    return f"{value.numerator}/{value.denominator}"


def _range(profile):
    values = list(profile.values())
    return [min(values), max(values)] if values else []


def _comb0(n: int, k: int) -> int:
    return 0 if n < 0 or k < 0 or k > n else comb(n, k)


def expected_core_good_per_pattern(order: int, k: int) -> int:
    """Exact per-pattern mass of the core defect-zero and defect-one layers."""

    shape = even_shape(order)
    a, b = shape.rows, shape.columns
    defect_zero = (2**k) * _comb0(a, k) * _comb0(b, k)
    repeated_x = a * _comb0(a - 1, k - 2) * _comb0(b, k)
    repeated_y = b * _comb0(b - 1, k - 2) * _comb0(a, k)
    return defect_zero + (2 ** (k - 1)) * (repeated_x + repeated_y)


def audit_case(order: int, k: int) -> dict:
    profile = direct_profile(order, k)
    patterns = all_patterns(k)
    pattern_domain = set(patterns)
    expected = Fraction(comb(order, k), factorial(k))
    item = {
        "order": order,
        "k": k,
        "patterns": factorial(k),
        "subsets": sum(profile.values()),
        "expected_per_pattern": _fraction(expected),
        "discrepancy": _fraction(exact_discrepancy(profile, order, k)),
        "profile_min_max": _range(profile),
        "profile_domain_exact": set(profile) == pattern_domain,
    }
    if order % 2 == 0:
        classes = classify_even_subsets(order, k)
        formula = clean_partial_formula(order, k)
        merged = merge_profiles(classes.values())
        core = classes["core_good"]
        core_range = _range(core)
        core_expected = expected_core_good_per_pattern(order, k)
        item.update(
            {
                "shape": even_shape(order).__dict__,
                "class_sizes": {name: sum(layer.values()) for name, layer in classes.items()},
                "core_good_min_max": core_range,
                "core_good_expected_per_pattern": core_expected,
                "core_good_formula_equal": (
                    set(core) == pattern_domain
                    and all(core[pattern] == core_expected for pattern in patterns)
                    and sum(core.values()) == factorial(k) * core_expected
                ),
                "class_pattern_domains_exact": all(
                    set(layer) == pattern_domain for layer in classes.values()
                ),
                "clean_formula_domain_exact": set(formula) == pattern_domain,
                "clean_partial_min_max": _range(classes["partial_one_clean"]),
                "classes_equal_direct": merged == profile,
                "clean_partial_formula_equal": formula == classes["partial_one_clean"],
                "balanced_prefix_max_abs_error": _fraction(
                    max((abs(x) for x in balanced_prefix_errors(even_shape(order))), default=Fraction(0))
                ),
            }
        )
    return item


def run() -> dict:
    results = [audit_case(order, k) for order, k in EXPECTED_CASES]
    even_results = [case for case in results if case["order"] % 2 == 0]
    geometric_match = all(
        geometric_oracle(order) == permutation(order)
        for order in range(1, 101)
    )
    return {
        "schema": 1,
        "python": platform.python_version(),
        "construction_orders_checked": [1, 80],
        "cases": results,
        "all_even_decompositions_match": all(
            case["classes_equal_direct"] is True for case in even_results
        ),
        "all_clean_partial_formulas_match": all(
            case["clean_partial_formula_equal"] is True for case in even_results
        ),
        "all_core_good_counts_match_formula": all(
            case["core_good_formula_equal"] is True for case in even_results
        ),
        "all_pattern_domains_exact": all(
            case["profile_domain_exact"] is True for case in results
        )
        and all(
            case["class_pattern_domains_exact"] is True
            and case["clean_formula_domain_exact"] is True
            for case in even_results
        ),
        "all_subset_totals_match": all(
            case["subsets"] == comb(case["order"], case["k"])
            for case in results
        ),
        "all_balanced_prefix_errors_below_one": all(
            Fraction(case["balanced_prefix_max_abs_error"]) < 1
            for case in even_results
        ),
        "all_permutations_valid": all(
            sorted(permutation(order)) == list(range(order)) for order in range(1, 81)
        ),
        "geometric_oracle_orders_checked": [1, 100],
        "geometric_oracle_matches": geometric_match,
    }


def validate_result(result: dict) -> None:
    failed = [name for name in REQUIRED_PREDICATES if result.get(name) is not True]
    cases_value = result.get("cases")
    cases = cases_value if isinstance(cases_value, list) else []
    actual_cases = [(case.get("order"), case.get("k")) for case in cases]
    case_failures = []
    if not isinstance(cases_value, list):
        case_failures.append("cases is not a list")
    if actual_cases != list(EXPECTED_CASES):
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
    if result.get("schema") != 1:
        case_failures.append("schema")
    if failed or case_failures:
        raise RuntimeError(
            f"verification failed: predicates={failed}, cases={case_failures}"
        )


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    result = run()
    validate_result(result)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
