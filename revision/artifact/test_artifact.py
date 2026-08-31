from __future__ import annotations

import copy
import os
import subprocess
import tempfile
import unittest
from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations
from math import comb, exp, factorial
from pathlib import Path
from unittest import mock

from revision import reproduce as reproduce_driver

from revision.artifact.construction import (
    balanced_partial_columns,
    even_shape,
    permutation,
    point_orders,
)
from revision.artifact.oracle import geometric_oracle
from revision.artifact.verify import (
    expected_core_good_per_pattern,
    run as run_audit,
    validate_result,
)
from revision.artifact.profiles import (
    all_patterns,
    balanced_prefix_errors,
    classify_even_subsets,
    clean_partial_formula,
    composition_profile_envelope,
    compositions,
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
    standardise,
    tie_colour_count,
    vandermonde_sums,
)
from revision.reproduce import (
    validate_audit_contract,
    validate_latex_log,
    validate_latex_recorder_text,
    validate_pdf_metadata,
    validate_unit_test_output,
)


class EveryOrderConstructionTests(unittest.TestCase):
    def test_independent_geometric_oracle_matches_every_small_order(self):
        for order in range(1, 101):
            with self.subTest(order=order):
                self.assertEqual(geometric_oracle(order), permutation(order))

    def test_every_small_order_is_a_permutation_and_odd_padding_is_northeast(self):
        for order in range(1, 81):
            with self.subTest(order=order):
                values = permutation(order)
                self.assertEqual(len(values), order)
                self.assertEqual(sorted(values), list(range(order)))
                if order > 1 and order % 2:
                    self.assertEqual(values[:-1], permutation(order - 1))
                    self.assertEqual(values[-1], order - 1)

    def test_near_square_shape_and_exact_size(self):
        for order in range(2, 1002, 2):
            with self.subTest(order=order):
                points, _, shape = point_orders(order)
                assert shape is not None
                self.assertEqual(len(points), order)
                self.assertEqual(shape.rows * shape.columns + shape.remainder, order // 2)
                self.assertLess(shape.remainder, shape.rows)
                self.assertLessEqual(shape.columns, shape.rows + 2)

    def test_balanced_partial_row_has_the_claimed_prefix_counts(self):
        for cells in range(1, 1001):
            order = 2 * cells
            shape = even_shape(order)
            self.assertEqual(
                shape.partial_columns,
                balanced_partial_columns(shape.columns, shape.remainder),
            )
            errors = balanced_prefix_errors(shape)
            self.assertEqual(errors[0], 0)
            self.assertEqual(errors[-1], 0)
            self.assertTrue(all(Fraction(-1) < error <= 0 for error in errors))
            for z in range(shape.columns + 1):
                expected = (shape.remainder * z) // shape.columns
                actual = sum(y <= z for y in shape.partial_columns)
                self.assertEqual(actual, expected)

    def test_vandermonde_identity_is_independent_of_final_rank(self):
        for columns in range(1, 16):
            for k in range(1, 8):
                with self.subTest(columns=columns, k=k):
                    self.assertEqual(
                        set(vandermonde_sums(columns, k)),
                        {comb(columns, k)},
                    )


class ExactCoreFormulaTests(unittest.TestCase):
    def test_tie_colour_count_requires_positive_compositions(self):
        self.assertEqual(tie_colour_count((0, 1), (2,), (1, 1)), 2)
        for invalid in ((0, 2), (3, -1), (True, 1), (1.0, 1), (1,)):
            with self.subTest(axis="x", invalid=invalid):
                with self.assertRaises(ValueError):
                    tie_colour_count((0, 1), invalid, (2,))
            with self.subTest(axis="y", invalid=invalid):
                with self.assertRaises(ValueError):
                    tie_colour_count((0, 1), (2,), invalid)

    def test_rectangular_formula_matches_independent_direct_profiles(self):
        for rows, columns, k in (
            (1, 3, 2),
            (1, 3, 3),
            (1, 4, 4),
            (2, 1, 3),
            (2, 3, 2),
            (2, 3, 3),
            (2, 4, 4),
            (3, 4, 5),
            (3, 5, 4),
        ):
            with self.subTest(rows=rows, columns=columns, k=k):
                points = tuple(
                    (x, y, colour)
                    for x in range(1, rows + 1)
                    for y in range(1, columns + 1)
                    for colour in (-1, 1)
                )
                x_order = sorted(
                    points,
                    key=lambda point: (
                        point[0],
                        -point[2] * point[1],
                        point[2],
                    ),
                )
                y_order = sorted(
                    points,
                    key=lambda point: (
                        point[1],
                        point[2] * point[0],
                        point[2],
                    ),
                )
                y_ranks = {point: rank for rank, point in enumerate(y_order)}
                direct = Counter(
                    {pattern: 0 for pattern in all_patterns(k)}
                )
                for chosen in combinations(x_order, k):
                    pattern = standardise(
                        tuple(y_ranks[point] for point in chosen)
                    )
                    direct[pattern] += 1
                formula = rectangular_profile_formula(rows, columns, k)
                self.assertEqual(formula, direct)
                self.assertEqual(sum(formula.values()), comb(len(points), k))

    def test_balanced_boundary_stability_on_multirow_exact_cases(self):
        bell = (1, 1, 2, 5, 15, 52)

        def point_data(cells):
            points = tuple(
                (x, y, colour)
                for x, y in sorted(cells)
                for colour in (-1, 1)
            )
            x_order = tuple(
                sorted(points, key=lambda point: (point[0], -point[2] * point[1], point[2]))
            )
            y_order = sorted(
                points, key=lambda point: (point[1], point[2] * point[0], point[2])
            )
            return x_order, {point: rank for rank, point in enumerate(y_order)}

        def profile(cells, k, clean_boundary=None):
            x_order, y_ranks = point_data(cells)
            counts = Counter({pattern: 0 for pattern in all_patterns(k)})
            for chosen in combinations(x_order, k):
                if clean_boundary is not None:
                    boundary_count = sum(
                        (point[0], point[1]) in clean_boundary for point in chosen
                    )
                    if (
                        boundary_count != 1
                        or len({point[0] for point in chosen}) != k
                        or len({point[1] for point in chosen}) != k
                    ):
                        continue
                counts[standardise(tuple(y_ranks[point] for point in chosen))] += 1
            return counts

        cases = (
            (1, 2, {(2, 1)}, 2),
            (1, 3, {(2, 1), (3, 3)}, 3),
            (2, 2, {(3, 1), (4, 1)}, 2),
            (2, 2, {(3, 1), (4, 1)}, 3),
            (2, 2, {(3, 1), (4, 2)}, 4),
            (2, 3, {(3, 1), (4, 3)}, 5),
            (3, 2, {(4, 1), (5, 2), (6, 2)}, 4),
        )
        for rows, columns, boundary, k in cases:
            with self.subTest(rows=rows, columns=columns, boundary=boundary, k=k):
                core = {
                    (x, y)
                    for x in range(1, rows + 1)
                    for y in range(1, columns + 1)
                }
                cells = core | boundary
                order = 2 * len(cells)
                weights = Counter(y for _, y in boundary)
                rank_sums = tuple(
                    sum(
                        weights[y]
                        * comb(y - 1, t - 1)
                        * comb(columns - y, k - t)
                        for y in range(1, columns + 1)
                    )
                    for t in range(1, k + 1)
                )
                average = Fraction(sum(rank_sums), k)
                delta_rank = max(abs(Fraction(value) - average) for value in rank_sums)
                formula = Counter(
                    {
                        pattern: 2**k * comb(rows, k - 1) * rank_sums[pattern[-1]]
                        for pattern in all_patterns(k)
                    }
                )
                self.assertEqual(profile(cells, k, boundary), formula)

                prefix_discrepancy = max(
                    abs(
                        Fraction(sum(weights[y] for y in range(1, z + 1)))
                        - Fraction(len(boundary) * z, columns)
                    )
                    for z in range(columns + 1)
                )
                self.assertLessEqual(
                    delta_rank,
                    2 * prefix_discrepancy * comb(columns - 1, k - 1),
                )

                core_points, _ = point_data(core)

                def collision_count(size, minimum_defect):
                    return sum(
                        2 * size
                        - len({point[0] for point in chosen})
                        - len({point[1] for point in chosen})
                        >= minimum_defect
                        for chosen in combinations(core_points, size)
                    )

                t_core = collision_count(k, 2)
                t_boundary = collision_count(k - 1, 1)
                maximum = max(rows, columns)
                minimum = min(rows, columns)
                for size, defect, actual in (
                    (k, 2, t_core),
                    (k - 1, 1, t_boundary),
                ):
                    bell_bound = Fraction(
                        2**size
                        * bell[size] ** 2
                        * maximum**size
                        * minimum ** (size - defect),
                        factorial(size),
                    )
                    self.assertLessEqual(actual, bell_bound)

                full = profile(cells, k)
                discrepancy = exact_discrepancy(full, order, k)
                master_bound = (
                    2**k * comb(rows, k - 1) * delta_rank
                    + t_core
                    + 2 * len(boundary) * t_boundary
                    + comb(2 * len(boundary), 2) * comb(order - 2, k - 2)
                    + 4
                    * rows
                    * len(boundary)
                    * comb(2 * rows * columns - 1, k - 2)
                )
                self.assertLessEqual(discrepancy, master_bound)

    def test_binomial_basis_formula_matches_direct_profiles(self):
        for side, k in (
            (2, 2),
            (3, 3),
            (4, 4),
            (5, 4),
            (3, 5),
            (4, 5),
            (5, 5),
        ):
            with self.subTest(side=side, k=k):
                formula = square_profile_formula(side, k)
                direct = direct_profile(2 * side * side, k)
                self.assertEqual(formula, direct)
                self.assertEqual(sum(formula.values()), comb(2 * side * side, k))

    def test_leading_coefficients_are_centred_and_have_exact_small_k_values(self):
        expected = {
            2: Fraction(1, 2),
            3: Fraction(4, 9),
            4: Fraction(5, 36),
            5: Fraction(1, 40),
            6: Fraction(43, 16200),
        }
        for k, coefficient in expected.items():
            with self.subTest(k=k):
                leading = square_leading_coefficients(k)
                self.assertEqual(set(leading), set(all_patterns(k)))
                self.assertEqual(sum(leading.values(), Fraction(0)), 0)
                self.assertEqual(square_leading_discrepancy(k), coefficient)

    def test_local_defect_two_formula_and_boundary_oscillation(self):
        for k in range(2, 7):
            with self.subTest(k=k):
                self.assertEqual(
                    square_local_leading_coefficients(k),
                    square_leading_coefficients(k),
                )
        expected = {
            0: Fraction(5, 36),
            1: Fraction(1, 6),
            2: Fraction(1, 3),
        }
        for appended_points, coefficient in expected.items():
            with self.subTest(appended_points=appended_points):
                leading = northeast_appended_leading_coefficients(
                    4, appended_points
                )
                self.assertEqual(max(abs(value) for value in leading.values()), coefficient)
                self.assertEqual(sum(leading.values(), Fraction(0)), 0)

    def test_explicit_simultaneous_bound_coefficients(self):
        for k in range(2, 101):
            with self.subTest(k=k):
                global_exact = explicit_bound_coefficient(k, Fraction(3))
                refined_aspect = Fraction(k + 2, k)
                refined_exact = explicit_bound_coefficient(k, refined_aspect)
                self.assertEqual(
                    global_bound_coefficient(k),
                    Fraction(16 * k**3, 3 * factorial(k)),
                )
                self.assertEqual(
                    near_square_bound_coefficient(k),
                    Fraction(14 * k**3, 3 * factorial(k)),
                )
                beta = Fraction(factorial(k) - 1, factorial(k))
                endpoint_variation = 1 if k == 2 else 2
                one_collision = (k - 1) * (k - 2)
                for rho, observed in (
                    (Fraction(3), global_exact),
                    (refined_aspect, refined_exact),
                ):
                    interaction = (
                        comb(k, 3) * (rho + 1 / rho)
                        + comb(k, 2) * (2 * k - 3)
                    )
                    expected_exact = (
                        Fraction(2 * endpoint_variation, factorial(k - 1) ** 2)
                        + Fraction(2 * interaction, factorial(k))
                        + beta
                        * (
                            Fraction(2 * one_collision, factorial(k - 1))
                            + Fraction(3, factorial(k - 2))
                        )
                        + Fraction(beta, factorial(k - 1))
                    )
                    self.assertEqual(observed, expected_exact)
                self.assertLess(global_exact, global_bound_coefficient(k))
                self.assertLess(refined_exact, near_square_bound_coefficient(k))
                self.assertEqual(
                    interaction_moment_coefficient(k, Fraction(3)),
                    comb(k, 3) * Fraction(10, 3)
                    + comb(k, 2) * (2 * k - 3),
                )
        with self.assertRaises(ValueError):
            explicit_bound_coefficient(2, Fraction(0))

    def test_rectangular_aspect_and_fixed_offset_vectors(self):
        expected_aspects = {
            Fraction(1, 2): Fraction(13, 576),
            Fraction(1): Fraction(5, 288),
            Fraction(2): Fraction(13, 576),
        }
        identity = tuple(range(4))
        for aspect, expected in expected_aspects.items():
            with self.subTest(aspect=aspect):
                vector = rectangular_normalized_leading_coefficients(4, aspect)
                self.assertEqual(sum(vector.values(), Fraction(0)), 0)
                self.assertEqual(max(abs(value) for value in vector.values()), expected)
        square_aspect = rectangular_normalized_leading_coefficients(4, Fraction(1))
        self.assertEqual(square_aspect[identity], Fraction(-5, 288))
        self.assertEqual(square_aspect[(3, 1, 0, 2)], Fraction(1, 72))
        for r, epsilon, expected in (
            (0, 0, Fraction(5, 288)),
            (0, 1, Fraction(1, 48)),
            (1, 0, Fraction(1, 24)),
        ):
            with self.subTest(r=r, epsilon=epsilon):
                vector = fixed_offset_leading_coefficients(4, r, epsilon)
                self.assertEqual(sum(vector.values(), Fraction(0)), 0)
                self.assertEqual(
                    max(abs(value) for value in vector.values()) / 8,
                    expected,
                )
        zero_offset = fixed_offset_leading_coefficients(4, 0, 0)
        self.assertEqual(zero_offset[identity], Fraction(-5, 36))
        self.assertEqual(zero_offset[(3, 1, 0, 2)], Fraction(1, 9))

    def test_composition_envelopes_and_critical_kernel(self):
        for rows, columns, k in ((2, 3, 2), (3, 4, 3), (4, 5, 4)):
            with self.subTest(rows=rows, columns=columns, k=k):
                self.assertGreaterEqual(
                    composition_profile_envelope(rows, columns, k),
                    max(rectangular_profile_formula(rows, columns, k).values()),
                )
                self.assertGreaterEqual(defect_profile_envelope(rows, columns, k), 0)
                direct_defect_envelope = sum(
                    2**k * comb(rows, len(alpha)) * comb(columns, len(beta))
                    for alpha in compositions(k)
                    for beta in compositions(k)
                    if 2 * k - len(alpha) - len(beta) >= 2
                )
                self.assertEqual(
                    defect_profile_envelope(rows, columns, k),
                    direct_defect_envelope,
                )
                self.assertGreaterEqual(
                    multi_boundary_envelope(rows, columns, 2, k), 0
                )
        rows = columns = boundary = 100
        k = 9
        scale = Fraction(2**k * (rows * columns) ** k, factorial(k) ** 2)
        observed = float(
            Fraction(
                multi_boundary_envelope(rows, columns, boundary, k),
                scale,
            )
        )
        z = k * (k - 1) * (Fraction(1, rows) + Fraction(1, columns))
        y = Fraction(k * k * boundary, rows * columns)
        old_bound = exp(float(y)) - 1 - float(y)
        corrected_bound = exp(float(z) / 2) * old_bound
        self.assertGreater(observed, old_bound)
        self.assertLessEqual(observed, corrected_bound)
        left = critical_kernel(4, 5, 2, (5, 1))
        right = critical_kernel(4, 5, 2, (5, 5))
        self.assertEqual(left[(0, 1)], Fraction(-32))
        self.assertEqual(left[(1, 0)], Fraction(32))
        self.assertEqual(
            {pattern: left[pattern] + right[pattern] for pattern in left},
            {pattern: Fraction(0) for pattern in left},
        )
        interior = critical_kernel(3, 3, 2, (2, 2))
        self.assertEqual(interior[(0, 1)], Fraction(0))
        self.assertEqual(interior[(1, 0)], Fraction(0))

    def test_exact_discrepancy_includes_omitted_zero_bins(self):
        patterns = all_patterns(3)
        sparse = Counter({pattern: 4 for pattern in patterns[:-1]})
        self.assertNotIn(patterns[-1], sparse)
        self.assertEqual(exact_discrepancy(sparse, 6, 3), Fraction(10, 3))

    def test_square_four_profile_has_the_correct_exact_discrepancy(self):
        identity = tuple(range(4))
        for side in range(2, 11):
            with self.subTest(side=side):
                profile = square_profile_formula(side, 4)
                order = 2 * side * side
                identity_deviation = abs(
                    Fraction(profile[identity]) - Fraction(comb(order, 4), factorial(4))
                )
                expected_identity = Fraction(
                    5 * side**2 * (side**2 - 1) * (4 * side**2 - 9), 144
                )
                self.assertEqual(identity_deviation, expected_identity)
                target = Fraction(comb(order, 4), factorial(4))
                scale = Fraction(144, side**2 * (side**2 - 1))
                observed_classes = Counter(
                    (Fraction(value) - target) * scale
                    for value in profile.values()
                )
                expected_classes = Counter()
                for value, multiplicity in (
                    (-5 * (4 * side**2 - 9), 1),
                    (-(12 * side**2 - 13), 3),
                    (4 * side**2 - 3, 9),
                    (-(4 * side**2 - 5), 3),
                    (-11, 6),
                    (16 * side**2 - 3, 2),
                ):
                    expected_classes[value] += multiplicity
                self.assertEqual(observed_classes, expected_classes)
                labelled_classes = (
                    (-5 * (4 * side**2 - 9), ("1234",)),
                    (-(12 * side**2 - 13), ("1243", "1324", "1432")),
                    (
                        4 * side**2 - 3,
                        (
                            "1342", "1423", "2143", "2413", "2431",
                            "3142", "3412", "4132", "4231",
                        ),
                    ),
                    (-(4 * side**2 - 5), ("2134", "3214", "4321")),
                    (-11, ("2314", "2341", "3124", "3421", "4123", "4312")),
                    (16 * side**2 - 3, ("3241", "4213")),
                )
                for expected_value, words in labelled_classes:
                    for word in words:
                        pattern = tuple(int(character) - 1 for character in word)
                        self.assertEqual(
                            (Fraction(profile[pattern]) - target) * scale,
                            expected_value,
                        )
                if side >= 4:
                    self.assertEqual(
                        exact_discrepancy(profile, order, 4), expected_identity
                    )


class AuditContractTests(unittest.TestCase):
    def test_frozen_integrity_reads_filesystem_bytes_not_index_flags(self):
        with tempfile.TemporaryDirectory() as directory:
            repo = Path(directory)
            env = os.environ.copy()

            def git(*arguments: str) -> str:
                result = subprocess.run(
                    ["git", *arguments],
                    cwd=repo,
                    env=env,
                    check=True,
                    text=True,
                    stdout=subprocess.PIPE,
                    stderr=subprocess.STDOUT,
                )
                return result.stdout.strip()

            git("init", "-q")
            git("config", "user.name", "Reproduction Test")
            git("config", "user.email", "reproduction@example.invalid")
            frozen = repo / "frozen"
            frozen.mkdir()
            tracked = frozen / "value.txt"
            tracked.write_text("baseline\n", encoding="utf-8")
            git("add", "frozen/value.txt")
            git("commit", "-qm", "baseline")
            baseline = git("rev-parse", "HEAD")

            with (
                mock.patch.object(reproduce_driver, "BASELINE_HEAD", baseline),
                mock.patch.object(reproduce_driver, "FROZEN_PATHS", ("frozen",)),
            ):
                self.assertIn(
                    "directly matches",
                    reproduce_driver.check_frozen_integrity(repo, env),
                )

                git("update-index", "--skip-worktree", "frozen/value.txt")
                tracked.write_text("tampered\n", encoding="utf-8")
                with self.assertRaisesRegex(RuntimeError, "content mismatch"):
                    reproduce_driver.check_frozen_integrity(repo, env)

                git("update-index", "--no-skip-worktree", "frozen/value.txt")
                tracked.write_text("baseline\n", encoding="utf-8")
                (frozen / "extra.txt").write_text("extra\n", encoding="utf-8")
                with self.assertRaisesRegex(RuntimeError, "extra="):
                    reproduce_driver.check_frozen_integrity(repo, env)

                (frozen / "extra.txt").unlink()
                tracked.unlink()
                with self.assertRaisesRegex(RuntimeError, "missing="):
                    reproduce_driver.check_frozen_integrity(repo, env)

    def test_false_scientific_predicate_and_missing_case_are_release_blocking(self):
        result = run_audit()
        validate_result(result)
        validate_audit_contract(result)

        false_result = dict(result)
        false_result["geometric_oracle_matches"] = False
        with self.assertRaises(RuntimeError):
            validate_result(false_result)
        with self.assertRaises(RuntimeError):
            validate_audit_contract(false_result)

        missing_case = dict(result)
        missing_case["cases"] = result["cases"][:-1]
        with self.assertRaises(RuntimeError):
            validate_audit_contract(missing_case)

        erased_core = {**result, "cases": [dict(case) for case in result["cases"]]}
        erased_core["cases"][1]["core_good_formula_equal"] = False
        with self.assertRaises(RuntimeError):
            validate_result(erased_core)
        with self.assertRaises(RuntimeError):
            validate_audit_contract(erased_core)

        broken_square = {
            **result,
            "square_formula_cases": [
                dict(case) for case in result["square_formula_cases"]
            ],
        }
        broken_square["square_formula_cases"][0]["formula_domain_exact"] = False
        with self.assertRaises(RuntimeError):
            validate_result(broken_square)
        with self.assertRaises(RuntimeError):
            validate_audit_contract(broken_square)

        missing_leading = dict(result)
        missing_leading["square_leading_discrepancy"] = {
            key: value
            for key, value in result["square_leading_discrepancy"].items()
            if key != "6"
        }
        with self.assertRaises(RuntimeError):
            validate_result(missing_leading)
        with self.assertRaises(RuntimeError):
            validate_audit_contract(missing_leading)

        wrong_boundary = dict(result)
        wrong_boundary["square_four_boundary_leading"] = {
            **result["square_four_boundary_leading"],
            "2": "1/4",
        }
        with self.assertRaises(RuntimeError):
            validate_result(wrong_boundary)
        with self.assertRaises(RuntimeError):
            validate_audit_contract(wrong_boundary)

        impossible_payloads = []
        impossible_patterns = copy.deepcopy(result)
        impossible_patterns["cases"][0]["patterns"] = 0
        impossible_payloads.append(impossible_patterns)
        negative_prefix = copy.deepcopy(result)
        negative_prefix["cases"][0]["balanced_prefix_max_abs_error"] = "-999/1"
        impossible_payloads.append(negative_prefix)
        negative_class = copy.deepcopy(result)
        negative_class["cases"][0]["class_sizes"]["core_bad"] = -1
        impossible_payloads.append(negative_class)
        wrong_range = copy.deepcopy(result)
        wrong_range["cases"][0]["profile_min_max"] = [10, -1]
        impossible_payloads.append(wrong_range)
        wrong_discrepancy = copy.deepcopy(result)
        wrong_discrepancy["cases"][0]["discrepancy"] = "0/1"
        impossible_payloads.append(wrong_discrepancy)
        mutated_profile = copy.deepcopy(result)
        profile_keys = list(mutated_profile["cases"][0]["profile_counts"])
        mutated_profile["cases"][0]["profile_counts"][profile_keys[0]] += 1
        mutated_profile["cases"][0]["profile_counts"][profile_keys[1]] -= 1
        impossible_payloads.append(mutated_profile)
        missing_profile_bin = copy.deepcopy(result)
        missing_profile_bin["cases"][0]["profile_counts"].pop(profile_keys[0])
        impossible_payloads.append(missing_profile_bin)
        reversed_keys = copy.deepcopy(result)
        reversed_keys["cases"][0]["profile_counts"] = {
            ",".join(reversed(key.split(","))): value
            for key, value in reversed_keys["cases"][0]["profile_counts"].items()
        }
        impossible_payloads.append(reversed_keys)
        release_only_payloads = []
        wrong_literal_vector = copy.deepcopy(result)
        wrong_literal_vector["square_leading_vectors"]["4"]["1,2,3,4"] = "5/36"
        release_only_payloads.append(wrong_literal_vector)
        wrong_kernel = copy.deepcopy(result)
        wrong_kernel["critical_kernel_vectors"]["4,5,2,5,1"]["1,2"] = "-64/1"
        release_only_payloads.append(wrong_kernel)
        wrong_envelope = copy.deepcopy(result)
        wrong_envelope["factorial_envelopes"][0]["multi_boundary_2"] = 0
        release_only_payloads.append(wrong_envelope)
        wrong_identity_label = copy.deepcopy(result)
        first_case = wrong_identity_label["cases"][0]
        first_case["profile_counts"]["1,2,3,4"] = first_case["profile_counts"]["4,3,2,1"]
        release_only_payloads.append(wrong_identity_label)
        nonidentity_relabel = copy.deepcopy(result)
        relabelled_profile = nonidentity_relabel["cases"][3]["profile_counts"]
        left_key, right_key = "1,2,4,3", "1,3,4,2"
        self.assertNotEqual(relabelled_profile[left_key], relabelled_profile[right_key])
        relabelled_profile[left_key], relabelled_profile[right_key] = (
            relabelled_profile[right_key],
            relabelled_profile[left_key],
        )
        release_only_payloads.append(nonidentity_relabel)
        nonfixture_signflip = copy.deepcopy(result)
        sign_value = Fraction(
            nonfixture_signflip["square_leading_vectors"]["4"][left_key]
        )
        nonfixture_signflip["square_leading_vectors"]["4"][left_key] = (
            f"{-sign_value.numerator}/{sign_value.denominator}"
        )
        release_only_payloads.append(nonfixture_signflip)
        wrong_aspect_vector = copy.deepcopy(result)
        aspect_key = next(iter(wrong_aspect_vector["rectangular_aspect_vectors"]))
        pattern_key = next(iter(wrong_aspect_vector["rectangular_aspect_vectors"][aspect_key]))
        wrong_aspect_vector["rectangular_aspect_vectors"][aspect_key][pattern_key] = "0/1"
        impossible_payloads.append(wrong_aspect_vector)
        inflated_check = copy.deepcopy(result)
        inflated_check["construction_orders_checked"] = [1, 8000]
        release_only_payloads.append(inflated_check)
        for payload in impossible_payloads:
            with self.assertRaises(RuntimeError):
                validate_result(payload)
        for payload in release_only_payloads:
            with self.assertRaises(RuntimeError):
                validate_result(payload)
            with self.assertRaises(RuntimeError):
                validate_audit_contract(payload)

        float_identifier = copy.deepcopy(result)
        float_identifier["cases"][0]["order"] = 8.0
        for malformed in (
            None,
            {**result, "cases": [None]},
            float_identifier,
        ):
            with self.assertRaises(RuntimeError):
                validate_result(malformed)  # type: ignore[arg-type]
            with self.assertRaises(RuntimeError):
                validate_audit_contract(malformed)  # type: ignore[arg-type]

        snapshot = Path("/home/jihoon/tmp/tasks/ssal12/recorder-test-snapshot")
        output = Path("/home/jihoon/tmp/tasks/ssal12/recorder-test-output")
        validate_latex_recorder_text(
            f"PWD {snapshot}\nINPUT revision/manuscript.tex\n"
            "INPUT /usr/share/texlive/texmf-dist/tex/latex/base/article.cls\n",
            snapshot,
            output,
        )
        with self.assertRaises(RuntimeError):
            validate_latex_recorder_text(
                f"PWD {snapshot}\nINPUT ../outside.tex\n", snapshot, output
            )

        validate_latex_log("This is a clean LaTeX log.\n")
        for warning in (
            "LaTeX Warning: synthetic failure",
            "LaTeX Font Warning: synthetic failure",
            "Package hyperref Warning: synthetic failure",
            "Class article Warning: synthetic failure",
            "pdfTeX warning (dest): synthetic failure",
            "Overfull \\hbox (1.0pt too wide)",
            "Underfull \\vbox (badness 10000)",
            "LaTeX Warning: There were undefined references.",
        ):
            with self.subTest(warning=warning):
                with self.assertRaisesRegex(RuntimeError, "blocking warnings"):
                    validate_latex_log(warning)

        valid_metadata = "\n".join(
            f"{key}: {value}"
            for key, value in reproduce_driver.EXPECTED_PDF_METADATA.items()
        )
        validate_pdf_metadata(valid_metadata)
        with self.assertRaisesRegex(RuntimeError, "PDF metadata mismatch"):
            validate_pdf_metadata(
                valid_metadata.replace(
                    reproduce_driver.EXPECTED_PDF_METADATA["Author"],
                    "BROKEN METADATA MUTANT",
                )
            )

        validate_unit_test_output("test_one ... ok\n\nRan 27 tests in 0.001s\n\nOK\n")
        with self.assertRaises(RuntimeError):
            validate_unit_test_output(
                "test_one ... skipped\n\nRan 27 tests in 0.000s\n\nOK (skipped=27)\n"
            )
        with self.assertRaises(RuntimeError):
            validate_unit_test_output("test_one ... ok\n\nRan 27 tests in 0.001s\n\nFAILED\n")


class IndependentProfileTests(unittest.TestCase):
    def test_proof_classes_partition_the_direct_profile_exactly(self):
        cases = [(order, k) for order in range(4, 25, 2) for k in range(2, min(4, order) + 1)]
        cases += [(12, 5), (16, 5), (20, 5)]
        for order, k in cases:
            with self.subTest(order=order, k=k):
                direct = direct_profile(order, k)
                classes = classify_even_subsets(order, k)
                self.assertEqual(merge_profiles(classes.values()), direct)
                self.assertEqual(sum(direct.values()), comb(order, k))
                self.assertEqual(set(direct), set(all_patterns(k)))

    def test_core_defect_zero_and_one_separately_uniform_multiple_rectangles(self):
        for order, ks in ((24, (2, 3, 4)), (40, (3, 4, 5))):
            points, y_ranks, shape = point_orders(order)
            assert shape is not None
            self.assertEqual(shape.remainder, 0)
            for k in ks:
                with self.subTest(order=order, k=k):
                    layers = {
                        defect: Counter({pattern: 0 for pattern in all_patterns(k)})
                        for defect in (0, 1)
                    }
                    for chosen in combinations(points, k):
                        defect = (
                            2 * k
                            - len({point.x for point in chosen})
                            - len({point.y for point in chosen})
                        )
                        if defect in layers:
                            pattern = standardise(tuple(y_ranks[point] for point in chosen))
                            layers[defect][pattern] += 1
                    for defect, layer in layers.items():
                        if sum(layer.values()):
                            self.assertEqual(
                                len(set(layer.values())),
                                1,
                                msg=f"defect {defect} is nonuniform",
                            )

    def test_complete_core_defect_zero_and_one_are_exactly_uniform(self):
        cases = [(order, k) for order in range(8, 27, 2) for k in range(2, min(5, order) + 1)]
        for order, k in cases:
            with self.subTest(order=order, k=k):
                good = classify_even_subsets(order, k)["core_good"]
                expected = expected_core_good_per_pattern(order, k)
                patterns = set(all_patterns(k))
                self.assertEqual(set(good), patterns)
                self.assertEqual(
                    {good[pattern] for pattern in patterns}, {expected}
                )
                self.assertEqual(sum(good.values()), factorial(k) * expected)

    def test_profile_contract_rejects_out_of_theorem_inputs(self):
        for order, k in ((1, 0), (10, 0), (10, 1), (10, 11)):
            with self.subTest(order=order, k=k):
                with self.assertRaises(ValueError):
                    direct_profile(order, k)
                with self.assertRaises(ValueError):
                    exact_discrepancy(Counter(), order, k)
                if order > 0 and order % 2 == 0:
                    with self.assertRaises(ValueError):
                        classify_even_subsets(order, k)
                    with self.assertRaises(ValueError):
                        clean_partial_formula(order, k)

    def test_clean_partial_class_matches_closed_formula_pattern_by_pattern(self):
        cases = [(order, k) for order in range(4, 31, 2) for k in range(2, min(4, order) + 1)]
        cases += [(26, 4), (42, 5), (44, 5)]
        for order, k in cases:
            with self.subTest(order=order, k=k):
                direct = classify_even_subsets(order, k)["partial_one_clean"]
                formula = clean_partial_formula(order, k)
                self.assertEqual(direct, formula)
                shape = even_shape(order)
                if (
                    shape.remainder
                    and shape.rows >= k - 1
                    and shape.columns >= k
                ):
                    self.assertGreater(sum(direct.values()), 0)

    def test_exact_discrepancy_includes_zero_patterns_and_sums_layers(self):
        order, k = 10, 4
        direct = direct_profile(order, k)
        classes = classify_even_subsets(order, k)
        merged = merge_profiles(classes.values())
        self.assertEqual(merged, direct)
        expected = Fraction(comb(order, k), factorial(k))
        manual = max(abs(Fraction(direct[p]) - expected) for p in permutations(range(k)))
        self.assertEqual(exact_discrepancy(direct, order, k), manual)

    def test_odd_padding_count_change_is_bounded_pattern_by_pattern(self):
        for odd_order, k in ((9, 3), (11, 4), (15, 4), (17, 5)):
            with self.subTest(order=odd_order, k=k):
                old = direct_profile(odd_order - 1, k)
                new = direct_profile(odd_order, k)
                bound = comb(odd_order - 1, k - 1)
                self.assertEqual(sum(new.values()) - sum(old.values()), bound)
                for pattern in all_patterns(k):
                    difference = new[pattern] - old[pattern]
                    self.assertGreaterEqual(difference, 0)
                    self.assertLessEqual(difference, bound)
                    if pattern[-1] != k - 1:
                        self.assertEqual(difference, 0)

    def test_same_axis_disjoint_pair_collisions_are_uniform(self):
        order, k = 32, 4
        points, y_ranks, _ = point_orders(order)
        x_pair_layer = Counter({pattern: 0 for pattern in all_patterns(k)})
        y_pair_layer = Counter({pattern: 0 for pattern in all_patterns(k)})
        for chosen in combinations(points, k):
            x_multiplicities = Counter(point.x for point in chosen)
            y_multiplicities = Counter(point.y for point in chosen)
            pattern = standardise(tuple(y_ranks[point] for point in chosen))
            if (
                len(y_multiplicities) == k
                and max(x_multiplicities.values()) <= 2
                and len(x_multiplicities) < k - 1
            ):
                x_pair_layer[pattern] += 1
            if (
                len(x_multiplicities) == k
                and max(y_multiplicities.values()) <= 2
                and len(y_multiplicities) < k - 1
            ):
                y_pair_layer[pattern] += 1
        self.assertGreater(sum(x_pair_layer.values()), 0)
        self.assertGreater(sum(y_pair_layer.values()), 0)
        self.assertEqual(len(set(x_pair_layer.values())), 1)
        self.assertEqual(len(set(y_pair_layer.values())), 1)

    def test_square_case_reproduces_predecessor_layer_counts(self):
        classes = classify_even_subsets(50, 5)
        # The core is the full 5x5 square and there is no partial row.
        self.assertEqual(set(classes["core_good"].values()), {672})
        # Split the aggregate independently to recover the predecessor D0/D1 values.
        points, ranks, _ = point_orders(50)
        by_defect = {0: Counter(), 1: Counter()}
        from itertools import combinations
        from revision.artifact.profiles import standardise
        for chosen in combinations(points, 5):
            defect = 10 - len({p.x for p in chosen}) - len({p.y for p in chosen})
            if defect in by_defect:
                by_defect[defect][standardise(tuple(ranks[p] for p in chosen))] += 1
        self.assertEqual(set(by_defect[0].values()), {32})
        self.assertEqual(set(by_defect[1].values()), {640})


if __name__ == "__main__":
    unittest.main()
