from __future__ import annotations

import unittest
from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations
from math import comb, factorial, isqrt
from typing import Any, cast

from validation.construction import (
    balanced_partial_columns,
    even_shape,
    permutation,
    point_orders,
)
from validation.independent import (
    build_permutation,
    enumerate_profiles,
    mutation_variants,
)
from validation.oracle import geometric_oracle
from validation.profiles import (
    _local_statistics,
    all_patterns,
    balanced_prefix_errors,
    classify_even_subsets,
    clean_partial_formula,
    compositions,
    direct_profile,
    exact_discrepancy,
    merge_profiles,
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
from validation.sharp_four import (
    CONTRAST_WEIGHTS,
    INTERIOR_CORRECTION_UNITS,
    INTERIOR_Q,
    INTERIOR_SIGNED_COUNTS,
    INTERIOR_SIMPSON_MULTIPLIER,
    INTERIOR_NEUTRAL_WEIGHTS,
    INTERIOR_TARGET_MOMENTS,
    PADDING_COUNTS,
    PADDING_DELTA,
    boundary_quadrature,
    circular_distance,
    composite_simpson_weights,
    compressed_padding_atoms,
    compressed_padding_counts,
    compressed_padding_spans,
    dimension_search_base,
    dimension_search_window,
    grouped_limiting_table,
    insertion_correction,
    interior_limiting_four_vector,
    interior_lower_bound,
    maximum_absolute,
    padding_mass,
    padding_point_at,
    projected_padding_moments,
    raw_moment_matrix,
    sharp_dimensions,
    sharp_family_spec,
    sharp_permutation,
    sharp_point_orders,
    seven_pattern_contrast,
    shifted_partial_columns,
    shifted_prefix_errors,
    signed_projected_moments,
    signed_witness_counts,
)


def comb0(n: int, k: int) -> int:
    return 0 if n < 0 or k < 0 or k > n else comb(n, k)


def expected_core_good_per_pattern(order: int, k: int) -> int:
    shape = even_shape(order)
    rows, columns = shape.rows, shape.columns
    defect_zero = (2**k) * comb0(rows, k) * comb0(columns, k)
    repeated_x = rows * comb0(rows - 1, k - 2) * comb0(columns, k)
    repeated_y = columns * comb0(columns - 1, k - 2) * comb0(rows, k)
    return defect_zero + (2 ** (k - 1)) * (repeated_x + repeated_y)


class EveryOrderConstructionTests(unittest.TestCase):
    def test_independent_geometric_oracle_matches_small_orders(self) -> None:
        for order in range(1, 101):
            with self.subTest(order=order):
                self.assertEqual(geometric_oracle(order), permutation(order))

    def test_every_small_order_is_a_permutation_and_odd_padding_is_northeast(self) -> None:
        for order in range(1, 81):
            with self.subTest(order=order):
                values = permutation(order)
                self.assertEqual(sorted(values), list(range(order)))
                if order > 1 and order % 2:
                    self.assertEqual(values[:-1], permutation(order - 1))
                    self.assertEqual(values[-1], order - 1)

    def test_near_square_shape_and_exact_size(self) -> None:
        for order in range(2, 1002, 2):
            with self.subTest(order=order):
                points, _, shape = point_orders(order)
                assert shape is not None
                self.assertEqual(len(points), order)
                self.assertEqual(
                    shape.rows * shape.columns + shape.remainder,
                    order // 2,
                )
                self.assertLess(shape.remainder, shape.rows)
                self.assertLessEqual(shape.columns, shape.rows + 2)

    def test_balanced_partial_row_has_claimed_prefix_counts(self) -> None:
        for cells in range(1, 1001):
            shape = even_shape(2 * cells)
            self.assertEqual(
                shape.partial_columns,
                balanced_partial_columns(shape.columns, shape.remainder),
            )
            errors = balanced_prefix_errors(shape)
            self.assertEqual(errors[0], 0)
            self.assertEqual(errors[-1], 0)
            self.assertTrue(all(Fraction(-1) < error <= 0 for error in errors))
            for endpoint in range(shape.columns + 1):
                expected = (shape.remainder * endpoint) // shape.columns
                observed = sum(y <= endpoint for y in shape.partial_columns)
                self.assertEqual(observed, expected)

    def test_vandermonde_identity_is_independent_of_final_rank(self) -> None:
        for columns in range(1, 16):
            for k in range(1, 8):
                with self.subTest(columns=columns, k=k):
                    self.assertEqual(set(vandermonde_sums(columns, k)), {comb(columns, k)})


class ExactProfileTests(unittest.TestCase):
    def test_tie_colour_count_rejects_nonpositive_compositions(self) -> None:
        self.assertEqual(tie_colour_count((0, 1), (2,), (1, 1)), 2)
        for invalid in ((0, 2), (3, -1), (True, 1), (1.0, 1), (1,)):
            with self.subTest(invalid=invalid):
                with self.assertRaises(ValueError):
                    tie_colour_count((0, 1), invalid, (2,))  # type: ignore[arg-type]

    def test_rectangular_formula_matches_direct_profiles(self) -> None:
        cases = (
            (1, 3, 2),
            (1, 3, 3),
            (1, 4, 4),
            (2, 3, 2),
            (2, 3, 3),
            (2, 4, 4),
            (3, 4, 5),
        )
        for rows, columns, k in cases:
            with self.subTest(rows=rows, columns=columns, k=k):
                points = tuple(
                    (x, y, colour)
                    for x in range(1, rows + 1)
                    for y in range(1, columns + 1)
                    for colour in (-1, 1)
                )
                x_order = sorted(points, key=lambda point: (point[0], -point[2] * point[1], point[2]))
                y_order = sorted(points, key=lambda point: (point[1], point[2] * point[0], point[2]))
                y_ranks = {point: rank for rank, point in enumerate(y_order)}
                direct = Counter({pattern: 0 for pattern in all_patterns(k)})
                for chosen in combinations(x_order, k):
                    direct[standardise(tuple(y_ranks[point] for point in chosen))] += 1
                formula = rectangular_profile_formula(rows, columns, k)
                self.assertEqual(formula, direct)
                self.assertEqual(sum(formula.values()), comb(len(points), k))

    def test_proof_classes_partition_the_direct_profile(self) -> None:
        cases = [
            (order, k)
            for order in range(4, 25, 2)
            for k in range(2, min(4, order) + 1)
        ]
        cases += [(12, 5), (16, 5), (20, 5)]
        for order, k in cases:
            with self.subTest(order=order, k=k):
                direct = direct_profile(order, k)
                classes = classify_even_subsets(order, k)
                self.assertEqual(merge_profiles(classes.values()), direct)
                self.assertEqual(sum(direct.values()), comb(order, k))

    def test_complete_core_defect_zero_and_one_are_uniform(self) -> None:
        cases = [
            (order, k)
            for order in range(8, 27, 2)
            for k in range(2, min(5, order) + 1)
        ]
        for order, k in cases:
            with self.subTest(order=order, k=k):
                good = classify_even_subsets(order, k)["core_good"]
                expected = expected_core_good_per_pattern(order, k)
                self.assertEqual(set(good), set(all_patterns(k)))
                self.assertEqual(set(good.values()), {expected})

    def test_clean_partial_class_matches_formula_pattern_by_pattern(self) -> None:
        cases = [
            (order, k)
            for order in range(4, 31, 2)
            for k in range(2, min(4, order) + 1)
        ]
        cases += [(42, 5), (44, 5)]
        for order, k in cases:
            with self.subTest(order=order, k=k):
                direct = classify_even_subsets(order, k)["partial_one_clean"]
                self.assertEqual(direct, clean_partial_formula(order, k))

    def test_full_partial_row_composition_formula_matches_direct_profile(self) -> None:
        """Check the exact grouped-colour identity behind Proposition 8.2."""

        order = 28
        k = 4
        points, ranks, shape = point_orders(order)
        assert shape is not None
        self.assertEqual((shape.rows, shape.columns, shape.remainder), (3, 4, 2))
        partial_x = shape.rows + 1
        partial_columns = set(shape.partial_columns)

        direct: Counter[tuple[int, ...]] = Counter(
            {pattern: 0 for pattern in all_patterns(k)}
        )
        for indices in combinations(range(order), k):
            chosen = [points[index] for index in indices]
            if any(point.x == partial_x for point in chosen):
                pattern = standardise([ranks[point] for point in chosen])
                direct[pattern] += 1

        parts = compositions(k)
        formula: Counter[tuple[int, ...]] = Counter()
        for pattern in all_patterns(k):
            total = 0
            for alpha in parts:
                p = len(alpha)
                choose_x = comb0(shape.rows, p - 1)
                if not choose_x:
                    continue
                last_x_positions = range(k - alpha[-1], k)
                for beta in parts:
                    q = len(beta)
                    if q > shape.columns:
                        continue
                    beta_blocks = tuple(
                        block
                        for block, multiplicity in enumerate(beta)
                        for _ in range(multiplicity)
                    )
                    required_ranks = {
                        beta_blocks[pattern[index]] for index in last_x_positions
                    }
                    selector_sum = sum(
                        all(
                            ordinates[rank] in partial_columns
                            for rank in required_ranks
                        )
                        for ordinates in combinations(
                            range(1, shape.columns + 1), q
                        )
                    )
                    total += (
                        choose_x
                        * tie_colour_count(pattern, alpha, beta)
                        * selector_sum
                    )
            formula[pattern] = total

        self.assertEqual(direct, formula)

    def test_odd_padding_count_change_is_bounded_pattern_by_pattern(self) -> None:
        for odd_order, k in ((9, 3), (11, 4), (15, 4), (17, 5)):
            with self.subTest(order=odd_order, k=k):
                old = direct_profile(odd_order - 1, k)
                new = direct_profile(odd_order, k)
                bound = comb(odd_order - 1, k - 1)
                self.assertEqual(sum(new.values()) - sum(old.values()), bound)
                for pattern_value in all_patterns(k):
                    difference = new[pattern_value] - old[pattern_value]
                    self.assertGreaterEqual(difference, 0)
                    self.assertLessEqual(difference, bound)
                    if pattern_value[-1] != k - 1:
                        self.assertEqual(difference, 0)

    def test_same_axis_disjoint_collision_pairs_are_uniform(self) -> None:
        order, k = 32, 4
        points, ranks, _ = point_orders(order)
        layers = [Counter({pattern: 0 for pattern in all_patterns(k)}) for _ in range(2)]
        for chosen in combinations(points, k):
            x_multiplicities = Counter(point.x for point in chosen)
            y_multiplicities = Counter(point.y for point in chosen)
            induced = standardise(tuple(ranks[point] for point in chosen))
            if (
                len(y_multiplicities) == k
                and max(x_multiplicities.values()) <= 2
                and len(x_multiplicities) < k - 1
            ):
                layers[0][induced] += 1
            if (
                len(x_multiplicities) == k
                and max(y_multiplicities.values()) <= 2
                and len(y_multiplicities) < k - 1
            ):
                layers[1][induced] += 1
        for layer in layers:
            self.assertGreater(sum(layer.values()), 0)
            self.assertEqual(len(set(layer.values())), 1)

    def test_complete_row_leading_defect_one_subclasses_are_uniform(self) -> None:
        """Mirror the grouped classes used in the repaired boundary-leading proof."""

        order, k = 32, 4
        points, ranks, shape = point_orders(order)
        assert shape is not None and shape.remainder == 0
        last_x = shape.rows
        groups = {
            ("x_collision", 1): Counter({pattern: 0 for pattern in all_patterns(k)}),
            ("x_collision", 2): Counter({pattern: 0 for pattern in all_patterns(k)}),
            ("y_collision", 1): Counter({pattern: 0 for pattern in all_patterns(k)}),
        }
        for chosen in combinations(points, k):
            if not any(point.x == last_x for point in chosen):
                continue
            x_counts = Counter(point.x for point in chosen)
            y_counts = Counter(point.y for point in chosen)
            key = None
            if len(x_counts) == k - 1 and len(y_counts) == k:
                key = ("x_collision", x_counts[last_x])
            elif len(x_counts) == k and len(y_counts) == k - 1:
                key = ("y_collision", 1)
            if key is not None:
                pattern = standardise(tuple(ranks[point] for point in chosen))
                groups[key][pattern] += 1

        for key, profile in groups.items():
            with self.subTest(key=key):
                self.assertGreater(sum(profile.values()), 0)
                self.assertEqual(len(set(profile.values())), 1)

    def test_exact_discrepancy_includes_zero_patterns(self) -> None:
        patterns = all_patterns(3)
        sparse = Counter({pattern: 4 for pattern in patterns[:-1]})
        self.assertEqual(exact_discrepancy(sparse, 6, 3), Fraction(10, 3))

    def test_square_profile_formula_matches_direct_profiles(self) -> None:
        for side, k in ((2, 2), (3, 3), (4, 4), (5, 4), (3, 5)):
            with self.subTest(side=side, k=k):
                formula = square_profile_formula(side, k)
                self.assertEqual(formula, direct_profile(2 * side * side, k))


class LeadingTermTests(unittest.TestCase):
    def test_square_leading_coefficients_have_known_values(self) -> None:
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
                self.assertEqual(sum(leading.values(), Fraction(0)), 0)
                self.assertEqual(square_leading_discrepancy(k), coefficient)

    def test_square_growth_witness_and_upper_bracket(self) -> None:
        def witness(m: int, q: int) -> tuple[int, ...]:
            values = [6 * m - 3 - 6 * j for j in range(m)]
            values += [8 + 6 * j for j in range(m - 1)] + [6 * m - 2]
            values += [6 * m - 8 - 6 * j for j in range(m - 1)] + [2]
            values += [7 + 6 * j for j in range(m - 1)] + [6 * m - 1]
            values += [6 * m - 7 - 6 * j for j in range(m - 1)] + [1]
            values += [6 + 6 * j for j in range(m - 1)]
            values += list(range(6 * m, 6 * m + q))
            return tuple(value - 1 for value in values)

        for m in range(2, 21):
            for q in range(6):
                pattern = witness(m, q)
                k = 6 * m - 1 + q
                with self.subTest(m=m, q=q):
                    self.assertEqual(sorted(pattern), list(range(k)))
                    t_x, t_y, peaks_x, peaks_y, interaction = _local_statistics(pattern)
                    self.assertEqual(
                        (t_x, t_y, peaks_x, peaks_y, interaction),
                        (k - 4, k - m - 1, 2, m - 1, -4 * (m - 1) + q),
                    )
                    g_value = (
                        t_x
                        + t_y
                        + Fraction(11 - 4 * k, 3)
                        - Fraction(k, k - 1) * interaction
                    )
                    expected = (
                        Fraction(k + 1, 3)
                        + m
                        - 2
                        + Fraction(q, 3)
                        + Fraction(k * (4 * m - 4 - q), k - 1)
                    )
                    self.assertEqual(g_value, expected)
                    self.assertGreater(g_value, Fraction(k + 1, 3))
                    self.assertLessEqual(g_value, Fraction(5 * k - 1, 3))

    def test_local_defect_two_formula_matches_composition_formula(self) -> None:
        for k in range(2, 7):
            with self.subTest(k=k):
                self.assertEqual(
                    square_local_leading_coefficients(k),
                    square_leading_coefficients(k),
                )

    def test_mixed_statistic_expectation(self) -> None:
        for k in range(2, 9):
            with self.subTest(k=k):
                total = sum(_local_statistics(pattern)[4] for pattern in all_patterns(k))
                self.assertEqual(Fraction(total, factorial(k)), Fraction(k - 1, k))

    def test_square_aspect_is_minimal_from_order_five(self) -> None:
        aspects = (
            Fraction(1, 4),
            Fraction(1, 2),
            Fraction(3, 4),
            Fraction(1),
            Fraction(4, 3),
            Fraction(2),
            Fraction(4),
        )
        for k in range(5, 10):
            square = max(
                abs(value)
                for value in rectangular_normalized_leading_coefficients(k, Fraction(1)).values()
            )
            for aspect in aspects:
                with self.subTest(k=k, aspect=aspect):
                    observed = max(
                        abs(value)
                        for value in rectangular_normalized_leading_coefficients(k, aspect).values()
                    )
                    self.assertGreaterEqual(observed, square)

    def test_four_point_nonsquare_aspect_strictly_improves_square(self) -> None:
        square = max(
            abs(value)
            for value in rectangular_normalized_leading_coefficients(4, Fraction(1)).values()
        )
        nonsquare = max(
            abs(value)
            for value in rectangular_normalized_leading_coefficients(4, Fraction(3, 4)).values()
        )
        self.assertLess(nonsquare, square)

    def test_square_four_exact_profile_classes_and_discrepancy(self) -> None:
        identity = tuple(range(4))
        for side in range(2, 11):
            with self.subTest(side=side):
                profile = square_profile_formula(side, 4)
                order = 2 * side * side
                target = Fraction(comb(order, 4), factorial(4))
                expected_identity = Fraction(
                    5 * side**2 * (side**2 - 1) * (4 * side**2 - 9),
                    144,
                )
                self.assertEqual(abs(Fraction(profile[identity]) - target), expected_identity)
                if side >= 4:
                    self.assertEqual(exact_discrepancy(profile, order, 4), expected_identity)

    def test_global_fourteen_thirds_normalization_inequalities(self) -> None:
        target = Fraction(14, 3)
        for k in range(2, 10001):
            complete_core_branch = Fraction(
                14 * k**3 - 22 * k**2 + k + 16,
                3 * k**3,
            )
            empty_core_branch = Fraction(2 * k**2 - 3 * k + 4, k**2)
            self.assertLess(complete_core_branch, target)
            self.assertLess(empty_core_branch, target)
        for cells in range(1, 1001):
            rows = isqrt(cells)
            columns = cells // rows
            self.assertLessEqual(columns - rows, 2)
            if rows * columns:
                aspect_excess = Fraction((columns - rows) ** 2, rows * columns)
                self.assertLessEqual(aspect_excess, Fraction(4, rows * columns))


class IndependentSignedGridTests(unittest.TestCase):
    def test_square_orders_and_good_layers_at_side_five(self) -> None:
        points, values = build_permutation(5)
        self.assertEqual(len(points), 50)
        self.assertEqual(sorted(values), list(range(1, 51)))
        profiles = enumerate_profiles(5, 5)
        self.assertEqual(set(profiles[0]), set(permutations(range(1, 6))))
        self.assertEqual(set(profiles[1]), set(permutations(range(1, 6))))
        self.assertEqual(set(profiles[0].values()), {32})
        self.assertEqual(set(profiles[1].values()), {640})

    def test_adversarial_mutations_break_defect_one_uniformity(self) -> None:
        normal = enumerate_profiles(4, 4)[1]
        self.assertEqual(len(set(normal.values())), 1)
        for name, config in mutation_variants().items():
            with self.subTest(name=name):
                profiles = enumerate_profiles(4, 4, **cast(Any, config))
                values = list(profiles[1].values())
                self.assertTrue(values)
                self.assertNotEqual(len(set(values)), 1)

    def test_total_discrepancy_is_bounded_by_bad_subsets(self) -> None:
        side, k = 3, 4
        profiles = enumerate_profiles(side, k)
        all_counts: Counter[tuple[int, ...]] = Counter()
        for layer in profiles.values():
            all_counts.update(layer)
        target = Fraction(comb(2 * side * side, k), factorial(k))
        discrepancy = max(
            abs(Fraction(all_counts[pattern]) - target)
            for pattern in permutations(range(1, k + 1))
        )
        self.assertLessEqual(discrepancy, sum(profiles[2].values()))

    def test_feasible_small_good_layers_are_uniform(self) -> None:
        for side, k in ((2, 2), (2, 3), (2, 4), (3, 2), (3, 3)):
            with self.subTest(side=side, k=k):
                profiles = enumerate_profiles(side, k)
                expected = set(permutations(range(1, k + 1)))
                for defect in (0, 1):
                    values = list(profiles[defect].values())
                    if not values:
                        continue
                    self.assertEqual(set(profiles[defect]), expected)
                    self.assertEqual(len(profiles[defect]), factorial(k))
                    self.assertEqual(len(set(values)), 1)


class SharpFourCompletionTests(unittest.TestCase):
    def test_shifted_selectors_have_exact_size_and_prefix_bound(self) -> None:
        for columns in range(2, 51):
            for remainder in range(1, columns):
                for delta in (Fraction(1, 2), Fraction(3, 10), PADDING_DELTA):
                    with self.subTest(columns=columns, remainder=remainder, delta=delta):
                        selected = shifted_partial_columns(columns, remainder, delta)
                        self.assertEqual(len(selected), remainder)
                        self.assertEqual(len(set(selected)), remainder)
                        self.assertTrue(all(1 <= y <= columns for y in selected))
                        self.assertLessEqual(
                            max(map(abs, shifted_prefix_errors(columns, remainder, delta))),
                            2,
                        )

    def test_boundary_quadrature_matches_manuscript_example(self) -> None:
        self.assertEqual(
            boundary_quadrature(4, 3, 5, 2, Fraction(1, 2)),
            Fraction(1, 125),
        )

    def test_dimension_search_is_exact_and_uses_the_public_window(self) -> None:
        for cells in (48, 49, 50, 100, 1_000, 10_000, 100_000):
            base = dimension_search_base(cells)
            window = dimension_search_window(base)
            self.assertEqual(base, isqrt(cells))
            self.assertLessEqual(base * base, cells)
            self.assertGreater((base + 1) ** 2, cells)
            self.assertTrue((window - 1) ** 3 < base * base <= window**3)
            dimensions = sharp_dimensions(cells)
            self.assertEqual(
                dimensions.rows * dimensions.columns + dimensions.remainder,
                cells,
            )
            self.assertTrue(base <= dimensions.columns <= base + window)
            self.assertEqual(dimensions.search_start, base)
            self.assertEqual(dimensions.search_length, window)
            self.assertTrue(0 <= dimensions.remainder < dimensions.columns)

            candidates = []
            for columns in range(base, base + window + 1):
                rows, remainder = divmod(cells, columns)
                candidates.append((circular_distance(remainder, columns), columns))
            expected_score, expected_columns = candidates[0]
            for score, columns in candidates[1:]:
                if score < expected_score or (score == expected_score and columns < expected_columns):
                    expected_score, expected_columns = score, columns
            self.assertEqual(
                (dimensions.row_distance, dimensions.columns),
                (expected_score, expected_columns),
            )

    def test_sigma_uses_the_exact_manuscript_fallback(self) -> None:
        for order in range(1, 101):
            self.assertEqual(sharp_permutation(order), permutation(order))

    def test_selected_witness_constants_and_simpson_identities(self) -> None:
        self.assertEqual(INTERIOR_Q, 36)
        self.assertEqual(
            INTERIOR_SIGNED_COUNTS,
            (
                (8462, 128983, 25205, -8181),
                (2843, -484704, -702, 1848),
                (-132861, 899370, -400410, 133470),
                (-28585, -76296, -110058, 41616),
            ),
        )
        self.assertEqual(INTERIOR_SIMPSON_MULTIPLIER, 100103)
        self.assertEqual(sum(map(sum, INTERIOR_SIGNED_COUNTS)), 0)
        weights = composite_simpson_weights(INTERIOR_Q)
        self.assertEqual(sum(weights), 3 * INTERIOR_Q)
        for degree in range(4):
            self.assertEqual(
                sum(Fraction(weight) * Fraction(index, INTERIOR_Q) ** degree
                    for index, weight in enumerate(weights)),
                Fraction(3 * INTERIOR_Q, degree + 1),
            )
        quarter = INTERIOR_NEUTRAL_WEIGHTS
        for degree in range(4):
            self.assertEqual(
                sum(Fraction(weight) * Fraction(index, 4) ** degree
                    for index, weight in enumerate(quarter)),
                Fraction(9, degree + 1),
            )

    def test_compressed_padding_is_positive_and_has_recorded_mass(self) -> None:
        self.assertEqual(PADDING_COUNTS[1] - PADDING_COUNTS[0], 81)
        for parity in (0, 1):
            with self.subTest(parity=parity):
                counts = compressed_padding_counts(parity)
                self.assertTrue(counts)
                self.assertTrue(all(amount > 0 for amount in counts.values()))
                self.assertEqual(sum(counts.values()), PADDING_COUNTS[parity])
                self.assertEqual(padding_mass(parity), PADDING_COUNTS[parity])
                atoms = compressed_padding_atoms(parity)
                self.assertEqual(
                    [(atom.u, atom.v) for atom in atoms],
                    sorted(counts),
                )
                self.assertEqual(
                    sum(atom.multiplicity for atom in atoms),
                    PADDING_COUNTS[parity],
                )

    def test_projected_moments_are_exact_for_signed_and_positive_witnesses(self) -> None:
        signed_raw = raw_moment_matrix(signed_witness_counts())
        self.assertEqual(signed_projected_moments(), INTERIOR_TARGET_MOMENTS)
        self.assertNotEqual(signed_raw, INTERIOR_TARGET_MOMENTS)
        for parity in (0, 1):
            with self.subTest(parity=parity):
                raw = raw_moment_matrix(compressed_padding_counts(parity))
                projected = projected_padding_moments(parity)
                self.assertEqual(projected, INTERIOR_TARGET_MOMENTS)
                self.assertNotEqual(raw, INTERIOR_TARGET_MOMENTS)
                for row in projected:
                    self.assertEqual(sum(row), 0)
                self.assertEqual(
                    tuple(tuple(value * 32 for value in row)
                          for row in projected),
                    INTERIOR_CORRECTION_UNITS,
                )
        self.assertEqual(projected_padding_moments(0), projected_padding_moments(1))

    def test_cutoff_and_geometry_are_checked_without_huge_allocation(self) -> None:
        dimensions = sharp_dimensions(50)
        self.assertEqual(dimensions.rows * dimensions.columns + dimensions.remainder, 50)
        for parity in (0, 1):
            mass = PADDING_COUNTS[parity]
            below = sharp_family_spec(mass + 98)
            at_cutoff = sharp_family_spec(mass + 100)
            self.assertTrue(below.fallback)
            self.assertEqual(below.core_size, 98)
            self.assertFalse(at_cutoff.fallback)
            self.assertEqual(at_cutoff.core_size, 100)
            self.assertIsNotNone(at_cutoff.dimensions)
            assert at_cutoff.dimensions is not None
            self.assertEqual(at_cutoff.dimensions.cells, 50)
            self.assertEqual(at_cutoff.dimensions.remainder, dimensions.remainder)

            spans = compressed_padding_spans(parity)
            self.assertEqual(spans[0].first_index, 1)
            self.assertEqual(spans[-1].last_index, mass)
            self.assertTrue(all(
                left.last_index + 1 == right.first_index
                for left, right in zip(spans, spans[1:])
            ))
            first_atom = spans[0].atom
            first = padding_point_at(dimensions.rows, dimensions.columns, parity, 1)
            self.assertEqual(
                first.x,
                Fraction(int(first_atom.u * dimensions.rows)) + Fraction(1, mass + 1),
            )
            self.assertEqual(
                first.y,
                Fraction(int(first_atom.v * dimensions.columns)) + Fraction(1, mass + 1),
            )
            second = padding_point_at(dimensions.rows, dimensions.columns, parity, 2)
            self.assertEqual(second.x - first.x, Fraction(1, mass + 1))
            self.assertEqual(second.y - first.y, Fraction(1, mass + 1))
            last_atom = spans[-1].atom
            last = padding_point_at(dimensions.rows, dimensions.columns, parity, mass)
            self.assertEqual(
                last.x,
                Fraction(int(last_atom.u * dimensions.rows)) + Fraction(mass, mass + 1),
            )
            self.assertEqual(
                last.y,
                Fraction(int(last_atom.v * dimensions.columns)) + Fraction(mass, mass + 1),
            )
            self.assertEqual(last.colour, 0)
            self.assertNotEqual(first.x.denominator, 1)
            self.assertNotEqual(last.x.denominator, 1)

            with self.assertRaises(MemoryError):
                sharp_point_orders(mass + 100)

    def test_exact_24_pattern_ledger_and_parity_independence(self) -> None:
        even = interior_limiting_four_vector(parity=0)
        odd = interior_limiting_four_vector(parity=1)
        self.assertEqual(even, odd)
        expected = {
            -2: {"1234", "1243", "1432", "3214", "3412", "3421", "4312", "4321"},
            -1: {"3142", "4123"},
            0: {"1324", "3124", "4132", "4231"},
            1: {"2341", "2413"},
            2: {"1342", "1423", "2134", "2143", "2314", "2431", "3241", "4213"},
        }
        observed: dict[int, set[str]] = {}
        for pattern, value in even.items():
            observed.setdefault(int(value * 288), set()).add(
                "".join(str(entry + 1) for entry in pattern)
            )
        self.assertEqual(observed, expected)
        groups = grouped_limiting_table()
        self.assertEqual(sum(len(patterns) for patterns in groups.values()), 24)
        self.assertIn(Fraction(1, 144), groups)

    def test_seven_pattern_contrast_and_limit_are_exact(self) -> None:
        final = interior_limiting_four_vector()
        maximum, patterns = maximum_absolute(final)
        self.assertEqual(maximum, Fraction(1, 144))
        self.assertEqual(len(patterns), 16)
        self.assertEqual(seven_pattern_contrast(final), Fraction(1, 18))
        self.assertEqual(seven_pattern_contrast(), Fraction(1, 18))
        self.assertEqual(interior_lower_bound(), Fraction(1, 144))
        self.assertEqual(sum(abs(value) for value in CONTRAST_WEIGHTS.values()), 8)
        for parity in (0, 1):
            for pattern in all_patterns(4):
                expected = Fraction(
                    sum(INTERIOR_CORRECTION_UNITS[row][pattern[row]] for row in range(4)),
                    1152,
                )
                self.assertEqual(insertion_correction(pattern, parity), expected)

    def test_contrast_weights_balance_each_position_value_pair(self) -> None:
        counts = {(row, column): 0 for row in range(4) for column in range(4)}
        for name, weight in CONTRAST_WEIGHTS.items():
            pattern = tuple(int(value) - 1 for value in name)
            for row, column in enumerate(pattern):
                counts[(row, column)] += weight
        self.assertEqual(set(counts.values()), {0})


if __name__ == "__main__":
    unittest.main()
