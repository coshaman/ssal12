"""Generate deterministic exact-arithmetic evidence for the successor theorem."""

from __future__ import annotations

import argparse
import json
import platform
from collections import Counter
from fractions import Fraction
from itertools import permutations
from math import comb, factorial
from pathlib import Path

from revision.artifact.construction import even_shape, permutation
from revision.artifact.oracle import geometric_oracle
from revision.artifact.profiles import (
    all_patterns,
    balanced_prefix_errors,
    classify_even_subsets,
    clean_partial_formula,
    composition_profile_envelope,
    critical_kernel,
    defect_profile_envelope,
    direct_profile,
    exact_discrepancy,
    explicit_bound_coefficient,
    fixed_offset_leading_coefficients,
    global_bound_coefficient,
    interaction_moment_coefficient,
    merge_profiles,
    multi_boundary_envelope,
    near_square_bound_coefficient,
    northeast_appended_leading_coefficients,
    rectangular_normalized_leading_coefficients,
    rectangular_profile_formula,
    square_leading_coefficients,
    square_leading_discrepancy,
    square_local_leading_coefficients,
    square_profile_formula,
)

REQUIRED_PREDICATES = (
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
SQUARE_FORMULA_CASES = ((2, 2), (3, 3), (4, 4), (4, 5))
EXPECTED_SQUARE_LEADING = {
    2: Fraction(1, 2),
    3: Fraction(4, 9),
    4: Fraction(5, 36),
    5: Fraction(1, 40),
    6: Fraction(43, 16200),
}
EXPECTED_SQUARE_FOUR_BOUNDARY = {
    0: Fraction(5, 36),
    1: Fraction(1, 6),
    2: Fraction(1, 3),
}
EXPECTED_RECTANGULAR_ASPECTS = {
    Fraction(1, 2): Fraction(13, 576),
    Fraction(1): Fraction(5, 288),
    Fraction(2): Fraction(13, 576),
}
EXPECTED_FIXED_OFFSETS = {
    (0, 0): Fraction(5, 288),
    (0, 1): Fraction(1, 48),
    (1, 0): Fraction(1, 24),
}


def _fraction(value: Fraction) -> str:
    return f"{value.numerator}/{value.denominator}"


def _pattern_key(pattern) -> str:
    return ",".join(str(value + 1) for value in pattern)


def _expected_profile_keys(k: int) -> set[str]:
    return {_pattern_key(pattern) for pattern in permutations(range(k))}


def _parse_pattern_key(key: str, k: int) -> tuple[int, ...] | None:
    if not isinstance(key, str):
        return None
    try:
        pattern = tuple(int(part) - 1 for part in key.split(","))
    except ValueError:
        return None
    if len(pattern) != k or sorted(pattern) != list(range(k)):
        return None
    return pattern


def _vector_json(vector: dict) -> dict[str, str]:
    return {_pattern_key(pattern): _fraction(value) for pattern, value in vector.items()}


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
        "profile_counts": {
            _pattern_key(pattern): profile[pattern] for pattern in patterns
        },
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
                "shape": {
                    **even_shape(order).__dict__,
                    "partial_columns": list(even_shape(order).partial_columns),
                },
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


def square_formula_case(side: int, k: int) -> dict:
    order = 2 * side * side
    formula = square_profile_formula(side, k)
    direct = direct_profile(order, k)
    domain = set(all_patterns(k))
    return {
        "side": side,
        "order": order,
        "k": k,
        "formula_equals_direct": formula == direct,
        "formula_domain_exact": set(formula) == domain,
        "formula_mass": sum(formula.values()),
        "expected_mass": comb(order, k),
    }


def square_four_exact_check() -> bool:
    identity = tuple(range(4))
    for side in range(2, 11):
        order = 2 * side * side
        profile = square_profile_formula(side, 4)
        expected = Fraction(
            5 * side**2 * (side**2 - 1) * (4 * side**2 - 9), 144
        )
        identity_deviation = abs(
            Fraction(profile[identity]) - Fraction(comb(order, 4), factorial(4))
        )
        if identity_deviation != expected:
            return False
        if side >= 4 and exact_discrepancy(profile, order, 4) != expected:
            return False
    return True


def run() -> dict:
    results = [audit_case(order, k) for order, k in EXPECTED_CASES]
    square_results = [
        square_formula_case(side, k) for side, k in SQUARE_FORMULA_CASES
    ]
    leading = {
        k: square_leading_coefficients(k) for k in EXPECTED_SQUARE_LEADING
    }
    local_leading = {
        k: square_local_leading_coefficients(k)
        for k in EXPECTED_SQUARE_LEADING
    }
    boundary_leading = {
        appended: max(
            abs(value)
            for value in northeast_appended_leading_coefficients(
                4, appended
            ).values()
        )
        for appended in EXPECTED_SQUARE_FOUR_BOUNDARY
    }
    aspect_vectors = {
        aspect: rectangular_normalized_leading_coefficients(4, aspect)
        for aspect in EXPECTED_RECTANGULAR_ASPECTS
    }
    fixed_offset_vectors = {
        key: fixed_offset_leading_coefficients(4, *key)
        for key in EXPECTED_FIXED_OFFSETS
    }
    left_kernel = critical_kernel(4, 5, 2, (5, 1))
    right_kernel = critical_kernel(4, 5, 2, (5, 5))
    cubic_match = all(
        explicit_bound_coefficient(k, Fraction(3))
        < global_bound_coefficient(k)
        and explicit_bound_coefficient(k, Fraction(k + 2, k))
        < near_square_bound_coefficient(k)
        and interaction_moment_coefficient(k, Fraction(3))
        == comb(k, 3) * Fraction(10, 3) + comb(k, 2) * (2 * k - 3)
        for k in range(2, 101)
    )
    envelope_match = all(
        composition_profile_envelope(rows, columns, k)
        >= max(rectangular_profile_formula(rows, columns, k).values())
        and defect_profile_envelope(rows, columns, k) >= 0
        and multi_boundary_envelope(rows, columns, 2, k) >= 0
        for rows, columns, k in ((2, 2, 2), (3, 3, 3), (4, 4, 4))
    )
    even_results = [case for case in results if case["order"] % 2 == 0]
    geometric_match = all(
        geometric_oracle(order) == permutation(order)
        for order in range(1, 101)
    )
    return {
        "schema": 4,
        "python": platform.python_version(),
        "construction_orders_checked": [1, 80],
        "cases": results,
        "square_formula_cases": square_results,
        "square_leading_discrepancy": {
            str(k): _fraction(square_leading_discrepancy(k))
            for k in EXPECTED_SQUARE_LEADING
        },
        "square_four_boundary_leading": {
            str(appended): _fraction(value)
            for appended, value in boundary_leading.items()
        },
        "square_leading_vectors": {
            str(k): _vector_json(vector) for k, vector in local_leading.items()
        },
        "rectangular_aspect_vectors": {
            _fraction(aspect): _vector_json(vector)
            for aspect, vector in aspect_vectors.items()
        },
        "fixed_offset_vectors": {
            f"{r},{epsilon}": _vector_json(vector)
            for (r, epsilon), vector in fixed_offset_vectors.items()
        },
        "critical_kernel_vectors": {
            "4,5,2,5,1": _vector_json(left_kernel),
            "4,5,2,5,5": _vector_json(right_kernel),
        },
        "factorial_envelopes": [
            {
                "rows": rows,
                "columns": columns,
                "k": k,
                "profile": composition_profile_envelope(rows, columns, k),
                "defect": defect_profile_envelope(rows, columns, k),
                "multi_boundary_2": multi_boundary_envelope(rows, columns, 2, k),
            }
            for rows, columns, k in ((2, 2, 2), (3, 3, 3), (4, 4, 4))
        ],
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
        "all_square_profile_formulas_match": all(
            case["formula_equals_direct"] is True for case in square_results
        ),
        "all_square_formula_domains_and_masses_exact": all(
            case["formula_domain_exact"] is True
            and case["formula_mass"] == case["expected_mass"]
            for case in square_results
        ),
        "square_leading_coefficients_match": all(
            sum(coefficients.values(), Fraction(0)) == 0
            and square_leading_discrepancy(k) == EXPECTED_SQUARE_LEADING[k]
            for k, coefficients in leading.items()
        ),
        "square_local_leading_formula_matches": all(
            local_leading[k] == leading[k] for k in EXPECTED_SQUARE_LEADING
        ),
        "square_four_boundary_oscillation_matches": (
            boundary_leading == EXPECTED_SQUARE_FOUR_BOUNDARY
        ),
        "square_four_exact_discrepancy_matches": square_four_exact_check(),
        "rectangular_aspect_leading_matches": all(
            sum(vector.values(), Fraction(0)) == 0
            and max(abs(value) for value in vector.values())
            == EXPECTED_RECTANGULAR_ASPECTS[aspect]
            for aspect, vector in aspect_vectors.items()
        ),
        "fixed_offset_limits_match": all(
            sum(vector.values(), Fraction(0)) == 0
            and max(abs(value) for value in vector.values()) / 8
            == EXPECTED_FIXED_OFFSETS[key]
            for key, vector in fixed_offset_vectors.items()
        ),
        "cubic_bound_coefficients_match": cubic_match,
        "critical_kernel_endpoint_cancellation": all(
            left_kernel[pattern] + right_kernel[pattern] == 0
            for pattern in left_kernel
        )
        and any(left_kernel.values()),
        "factorial_envelopes_valid": envelope_match,
        "all_permutations_valid": all(
            sorted(permutation(order)) == list(range(order)) for order in range(1, 81)
        ),
        "geometric_oracle_orders_checked": [1, 100],
        "geometric_oracle_matches": geometric_match,
    }


def validate_result(result: dict) -> None:
    if not isinstance(result, dict):
        raise RuntimeError("verification result is not an object")
    failed = [name for name in REQUIRED_PREDICATES if result.get(name) is not True]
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
    if not isinstance(cases_value, list):
        case_failures.append("cases is not a list")
    if not cases_are_objects:
        case_failures.append("cases contain non-objects")
    if not case_ids_are_ints:
        case_failures.append("case identifiers are not integers")
    if actual_cases != list(EXPECTED_CASES):
        case_failures.append(f"case list {actual_cases}")
    else:
        for case in cases:
            order, k = case["order"], case["k"]
            if case.get("subsets") != comb(order, k):
                case_failures.append(f"subset total at {(order, k)}")
            if case.get("patterns") != factorial(k):
                case_failures.append(f"pattern total at {(order, k)}")
            expected = Fraction(comb(order, k), factorial(k))
            if case.get("expected_per_pattern") != _fraction(expected):
                case_failures.append(f"expected count at {(order, k)}")
            profile_counts = case.get("profile_counts")
            profile_counts_valid = (
                isinstance(profile_counts, dict)
                and set(profile_counts) == _expected_profile_keys(k)
                and all(type(value) is int and value >= 0 for value in profile_counts.values())
            )
            if not profile_counts_valid:
                case_failures.append(f"profile counts at {(order, k)}")
                profile_values = []
            else:
                profile_values = list(profile_counts.values())
                if sum(profile_values) != comb(order, k):
                    case_failures.append(f"profile count mass at {(order, k)}")
                parsed_counts = {
                    _parse_pattern_key(key, k): value
                    for key, value in profile_counts.items()
                }
                if (
                    None in parsed_counts
                    or Counter(parsed_counts) != direct_profile(order, k)
                ):
                    case_failures.append(f"semantic profile labels at {(order, k)}")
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
                shape = even_shape(order)
                expected_shape = {
                    **shape.__dict__,
                    "partial_columns": list(shape.partial_columns),
                }
                if case.get("shape") != expected_shape:
                    case_failures.append(f"shape at {(order, k)}")
                class_sizes = case.get("class_sizes")
                expected_class_names = {
                    "core_good",
                    "core_bad",
                    "partial_at_least_two",
                    "partial_one_collision",
                    "partial_one_clean",
                }
                if not (
                    isinstance(class_sizes, dict)
                    and set(class_sizes) == expected_class_names
                    and all(
                        isinstance(value, int) and value >= 0
                        for value in class_sizes.values()
                    )
                    and sum(class_sizes.values()) == comb(order, k)
                ):
                    case_failures.append(f"class masses at {(order, k)}")
                core_expected = expected_core_good_per_pattern(order, k)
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
    if not isinstance(square_cases_value, list):
        case_failures.append("square_formula_cases is not a list")
    if not square_cases_are_objects:
        case_failures.append("square_formula_cases contain non-objects")
    if not square_case_ids_are_ints:
        case_failures.append("square formula identifiers are not integers")
    if actual_square_cases != list(SQUARE_FORMULA_CASES):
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
        str(k): _fraction(value) for k, value in EXPECTED_SQUARE_LEADING.items()
    }
    if result.get("square_leading_discrepancy") != expected_leading:
        case_failures.append("square leading discrepancy table")
    expected_boundary = {
        str(appended): _fraction(value)
        for appended, value in EXPECTED_SQUARE_FOUR_BOUNDARY.items()
    }
    if result.get("square_four_boundary_leading") != expected_boundary:
        case_failures.append("square four boundary leading table")
    expected_square_vectors = {
        str(k): _vector_json(square_local_leading_coefficients(k))
        for k in EXPECTED_SQUARE_LEADING
    }
    if result.get("square_leading_vectors") != expected_square_vectors:
        case_failures.append("square leading vectors")
    expected_aspect_vectors = {
        _fraction(aspect): _vector_json(
            rectangular_normalized_leading_coefficients(4, aspect)
        )
        for aspect in EXPECTED_RECTANGULAR_ASPECTS
    }
    if result.get("rectangular_aspect_vectors") != expected_aspect_vectors:
        case_failures.append("rectangular aspect vectors")
    expected_offset_vectors = {
        f"{r},{epsilon}": _vector_json(
            fixed_offset_leading_coefficients(4, r, epsilon)
        )
        for r, epsilon in EXPECTED_FIXED_OFFSETS
    }
    if result.get("fixed_offset_vectors") != expected_offset_vectors:
        case_failures.append("fixed offset vectors")
    expected_kernel_vectors = {
        "4,5,2,5,1": _vector_json(critical_kernel(4, 5, 2, (5, 1))),
        "4,5,2,5,5": _vector_json(critical_kernel(4, 5, 2, (5, 5))),
    }
    if result.get("critical_kernel_vectors") != expected_kernel_vectors:
        case_failures.append("critical kernel vectors")
    expected_envelopes = [
        {
            "rows": rows,
            "columns": columns,
            "k": k,
            "profile": composition_profile_envelope(rows, columns, k),
            "defect": defect_profile_envelope(rows, columns, k),
            "multi_boundary_2": multi_boundary_envelope(rows, columns, 2, k),
        }
        for rows, columns, k in ((2, 2, 2), (3, 3, 3), (4, 4, 4))
    ]
    if result.get("factorial_envelopes") != expected_envelopes:
        case_failures.append("factorial envelopes")
    if result.get("construction_orders_checked") != [1, 80]:
        case_failures.append("construction order range")
    if result.get("geometric_oracle_orders_checked") != [1, 100]:
        case_failures.append("geometric order range")
    if result.get("schema") != 4:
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
