"""Independent direct profiles and a closed-form clean-partial-row oracle."""

from __future__ import annotations

from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations
from math import comb, factorial
from typing import Iterable, Sequence

from .construction import EvenShape, Point, even_shape, point_orders

Pattern = tuple[int, ...]


def all_patterns(k: int) -> tuple[Pattern, ...]:
    if k < 0:
        raise ValueError("pattern size must be nonnegative")
    return tuple(permutations(range(k)))


def standardise(values: Sequence[int]) -> Pattern:
    """Return the relative order of pairwise-distinct values."""

    if len(set(values)) != len(values):
        raise ValueError("pattern values must be distinct")
    rank = {value: index for index, value in enumerate(sorted(values))}
    return tuple(rank[value] for value in values)


def direct_profile(order: int, k: int) -> Counter[Pattern]:
    """Enumerate all k-subsets from independently constructed total orders."""

    _validate_profile_args(order, k)
    points, y_ranks, _ = point_orders(order)
    result: Counter[Pattern] = Counter({pattern: 0 for pattern in all_patterns(k)})
    for chosen in combinations(points, k):
        result[standardise(tuple(y_ranks[point] for point in chosen))] += 1
    return result


def exact_discrepancy(profile: Counter[Pattern], order: int, k: int) -> Fraction:
    """Return max_tau |#tau-C(order,k)/k!| using exact arithmetic."""

    _validate_profile_args(order, k)
    expected = Fraction(comb(order, k), factorial(k))
    return max((abs(Fraction(profile[pattern]) - expected) for pattern in all_patterns(k)), default=Fraction(0))


def classify_even_subsets(order: int, k: int) -> dict[str, Counter[Pattern]]:
    """Partition all subsets into the five proof classes for even order."""

    _validate_profile_args(order, k)
    if order % 2:
        raise ValueError("order must be even")
    points, y_ranks, shape = point_orders(order)
    assert shape is not None
    categories = {
        name: Counter({pattern: 0 for pattern in all_patterns(k)})
        for name in (
            "core_good",
            "core_bad",
            "partial_at_least_two",
            "partial_one_collision",
            "partial_one_clean",
        )
    }
    partial_x = shape.rows + 1
    for chosen in combinations(points, k):
        partial_count = sum(point.x == partial_x for point in chosen)
        x_distinct = len({point.x for point in chosen})
        y_distinct = len({point.y for point in chosen})
        defect = 2 * k - x_distinct - y_distinct
        if partial_count == 0:
            category = "core_good" if defect <= 1 else "core_bad"
        elif partial_count >= 2:
            category = "partial_at_least_two"
        elif defect:
            category = "partial_one_collision"
        else:
            category = "partial_one_clean"
        pattern = standardise(tuple(y_ranks[point] for point in chosen))
        categories[category][pattern] += 1
    return categories


def clean_partial_formula(order: int, k: int) -> Counter[Pattern]:
    """Closed-form profile for exactly one partial-row point and no collisions."""

    _validate_profile_args(order, k)
    if order % 2:
        raise ValueError("order must be positive and even")
    shape = even_shape(order)
    result: Counter[Pattern] = Counter()
    choose_x = _comb0(shape.rows, k - 1)
    sums = {}
    for t in range(1, k + 1):
        sums[t] = sum(
            _comb0(y - 1, t - 1) * _comb0(shape.columns - y, k - t)
            for y in shape.partial_columns
        )
    for pattern in all_patterns(k):
        result[pattern] = (2**k) * choose_x * sums[pattern[-1] + 1]
    return result


def balanced_prefix_errors(shape: EvenShape) -> tuple[Fraction, ...]:
    """Return #R∩[z] - r*z/b for z=0,...,b."""

    partial = set(shape.partial_columns)
    count = 0
    errors = [Fraction(0)]
    for z in range(1, shape.columns + 1):
        count += z in partial
        errors.append(Fraction(count) - Fraction(shape.remainder * z, shape.columns))
    return tuple(errors)


def vandermonde_sums(columns: int, k: int) -> tuple[int, ...]:
    """Return sum_y C(y-1,t-1)C(b-y,k-t) for every t."""

    return tuple(
        sum(
            _comb0(y - 1, t - 1) * _comb0(columns - y, k - t)
            for y in range(1, columns + 1)
        )
        for t in range(1, k + 1)
    )


def merge_profiles(profiles: Iterable[Counter[Pattern]]) -> Counter[Pattern]:
    result: Counter[Pattern] = Counter()
    for profile in profiles:
        result.update(profile)
    return result


def _comb0(n: int, k: int) -> int:
    if n < 0 or k < 0 or k > n:
        return 0
    return comb(n, k)


def _validate_profile_args(order: int, k: int) -> None:
    if order < 1 or not (2 <= k <= order):
        raise ValueError("require order >= k >= 2")
