from __future__ import annotations

import unittest
from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations
from math import comb, factorial

from revision.artifact.construction import (
    balanced_partial_columns,
    even_shape,
    permutation,
    point_orders,
)
from revision.artifact.oracle import geometric_oracle
from revision.artifact.verify import (
    REQUIRED_PREDICATES,
    expected_core_good_per_pattern,
    validate_result,
)
from revision.artifact.profiles import (
    all_patterns,
    balanced_prefix_errors,
    classify_even_subsets,
    clean_partial_formula,
    direct_profile,
    exact_discrepancy,
    merge_profiles,
    standardise,
    vandermonde_sums,
)
from revision.reproduce import validate_audit_contract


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


class AuditContractTests(unittest.TestCase):
    def test_false_scientific_predicate_and_missing_case_are_release_blocking(self):
        result: dict = {name: True for name in REQUIRED_PREDICATES}
        result["schema"] = 1
        result["cases"] = [
            {
                "order": order,
                "k": k,
                "subsets": comb(order, k),
                "profile_domain_exact": True,
                **(
                    {
                        "classes_equal_direct": True,
                        "clean_partial_formula_equal": True,
                        "core_good_formula_equal": True,
                        "class_pattern_domains_exact": True,
                        "clean_formula_domain_exact": True,
                        "balanced_prefix_max_abs_error": "0/1",
                    }
                    if order % 2 == 0
                    else {}
                ),
            }
            for order, k in (
                (8, 4),
                (16, 2),
                (24, 3),
                (26, 4),
                (34, 4),
                (42, 5),
                (44, 5),
                (45, 5),
            )
        ]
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
