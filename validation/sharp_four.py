"""Exact finite checks for the all-size four-pattern completion.

The manuscript's asymptotic arguments remain the proof.  This module makes the
shifted selectors, deterministic dimension search, all-size permutation, and
limiting constants independently executable using only the standard library.
"""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from math import comb, factorial, floor, isqrt
from .construction import permutation as universal_permutation
from .profiles import _local_statistics, all_patterns


@dataclass(frozen=True)
class QuadraticFive:
    """The exact number ``rational + radical * sqrt(5)``."""

    rational: Fraction = Fraction(0)
    radical: Fraction = Fraction(0)

    @classmethod
    def scalar(cls, value: int | Fraction) -> "QuadraticFive":
        return cls(Fraction(value), Fraction(0))

    def __add__(self, other: "QuadraticFive") -> "QuadraticFive":
        return QuadraticFive(
            self.rational + other.rational,
            self.radical + other.radical,
        )

    def __sub__(self, other: "QuadraticFive") -> "QuadraticFive":
        return QuadraticFive(
            self.rational - other.rational,
            self.radical - other.radical,
        )

    def __neg__(self) -> "QuadraticFive":
        return QuadraticFive(-self.rational, -self.radical)

    def __mul__(self, other: "QuadraticFive") -> "QuadraticFive":
        return QuadraticFive(
            self.rational * other.rational
            + 5 * self.radical * other.radical,
            self.rational * other.radical
            + self.radical * other.rational,
        )

    def divide_scalar(self, value: int | Fraction) -> "QuadraticFive":
        divisor = Fraction(value)
        if divisor == 0:
            raise ZeroDivisionError
        return QuadraticFive(self.rational / divisor, self.radical / divisor)

    def sign(self) -> int:
        """Return the exact sign without a floating-point approximation."""

        a, b = self.rational, self.radical
        if b == 0:
            return (a > 0) - (a < 0)
        if b < 0:
            return -(-self).sign()
        if a >= 0:
            return 1
        comparison = 5 * b * b - a * a
        return (comparison > 0) - (comparison < 0)

    def absolute(self) -> "QuadraticFive":
        return self if self.sign() >= 0 else -self

    def __lt__(self, other: "QuadraticFive") -> bool:
        return (self - other).sign() < 0


KAPPA = QuadraticFive(Fraction(3), Fraction(-1))
KAPPA_INVERSE = QuadraticFive(Fraction(3, 4), Fraction(1, 4))
C_STAR = QuadraticFive(Fraction(1, 192), Fraction(1, 192))
D_STAR = QuadraticFive(Fraction(5, 2304), Fraction(1, 192))


@dataclass(frozen=True)
class SharpDimensions:
    cells: int
    rows: int
    columns: int
    remainder: int
    search_start: int
    search_length: int


@dataclass(frozen=True)
class SharpPoint:
    x: int
    y: Fraction
    colour: int


def shifted_partial_columns(
    columns: int,
    remainder: int,
    delta: Fraction,
) -> tuple[int, ...]:
    """Return the manuscript's exact shifted mechanical set ``R_delta``."""

    if columns < 2 or not (0 < remainder < columns):
        raise ValueError("require 0 < remainder < columns")
    if not isinstance(delta, Fraction) or not (0 < delta < 1):
        raise ValueError("delta must be a Fraction in (0,1)")
    result = tuple(
        floor((Fraction(j) - delta) * columns / remainder) + 1
        for j in range(1, remainder + 1)
    )
    if len(set(result)) != remainder or not all(1 <= y <= columns for y in result):
        raise AssertionError("shifted selector must contain distinct columns in [b]")
    return result


def shifted_prefix_errors(
    columns: int,
    remainder: int,
    delta: Fraction,
) -> tuple[Fraction, ...]:
    selected = set(shifted_partial_columns(columns, remainder, delta))
    count = 0
    errors = [Fraction(0)]
    for z in range(1, columns + 1):
        count += z in selected
        errors.append(Fraction(count) - Fraction(remainder * z, columns))
    return tuple(errors)


def boundary_quadrature(
    k: int,
    t: int,
    columns: int,
    remainder: int,
    delta: Fraction,
) -> Fraction:
    """Return the exact finite quantity ``q_{k,t}(b,R_delta)``."""

    if not (1 <= t <= k <= columns):
        raise ValueError("require 1 <= t <= k <= columns")
    selected = shifted_partial_columns(columns, remainder, delta)
    weighted = sum(
        comb(y - 1, t - 1) * comb(columns - y, k - t)
        for y in selected
    )
    density_average = Fraction(remainder, columns) * comb(columns, k)
    return Fraction(weighted - density_average, columns ** (k - 1))


def _integer_cube_root(value: int) -> int:
    """Return floor(value ** (1/3)) without floating-point rounding."""

    low = 0
    high = 1 << ((value.bit_length() + 2) // 3)
    while low + 1 < high:
        middle = (low + high) // 2
        if middle**3 <= value:
            low = middle
        else:
            high = middle
    return low


def sharp_dimensions(cells: int) -> SharpDimensions:
    """Execute the manuscript's deterministic aspect-selection search."""

    if cells < 50:
        raise ValueError("the sharp dimension search is defined for E >= 50")
    # Find floor(sqrt(cells/kappa)) by exact comparisons in Q(sqrt(5)).
    low, high = 0, isqrt(2 * cells) + 2  # 1/2 < kappa < 1.
    while low + 1 < high:
        middle = (low + high) // 2
        comparison = KAPPA * QuadraticFive.scalar(middle * middle)
        if (comparison - QuadraticFive.scalar(cells)).sign() <= 0:
            low = middle
        else:
            high = middle
    midpoint_square = (2 * low + 1) ** 2
    midpoint_comparison = (
        KAPPA * QuadraticFive.scalar(midpoint_square)
        - QuadraticFive.scalar(4 * cells)
    )
    start = low + (midpoint_comparison.sign() < 0)
    start = max(1, start)
    length = _integer_cube_root(start)
    candidates: list[tuple[QuadraticFive, int, int, int]] = []
    for columns in range(start, start + length + 1):
        rows = cells // columns
        remainder = cells - rows * columns
        score = (
            QuadraticFive(Fraction(remainder, columns) - 3, Fraction(1))
        ).absolute()
        candidates.append((score, columns, rows, remainder))
    _, columns, rows, remainder = min(candidates, key=lambda item: (item[0], item[1]))
    return SharpDimensions(cells, rows, columns, remainder, start, length)


def sharp_point_orders(
    order: int,
) -> tuple[list[SharpPoint], dict[SharpPoint, int], SharpDimensions | None]:
    """Return the exact point orders defining the manuscript's ``Sigma_N``."""

    if order <= 0:
        raise ValueError("order must be positive")
    if order < 100:
        values = universal_permutation(order)
        points = [SharpPoint(index + 1, Fraction(value + 1), 0) for index, value in enumerate(values)]
        return points, {point: point.y.numerator - 1 for point in points}, None

    even_order = order if order % 2 == 0 else order - 1
    dimensions = sharp_dimensions(even_order // 2)
    if dimensions.remainder == 0:
        values = universal_permutation(order)
        points = [SharpPoint(index + 1, Fraction(value + 1), 0) for index, value in enumerate(values)]
        return points, {point: point.y.numerator - 1 for point in points}, dimensions

    delta = Fraction(1, 2) if order % 2 == 0 else Fraction(3, 10)
    selected = shifted_partial_columns(
        dimensions.columns,
        dimensions.remainder,
        delta,
    )
    cells = [
        (x, Fraction(y))
        for x in range(1, dimensions.rows + 1)
        for y in range(1, dimensions.columns + 1)
    ]
    cells.extend((dimensions.rows + 1, Fraction(y)) for y in selected)
    points = [SharpPoint(x, y, colour) for x, y in cells for colour in (-1, 1)]
    if order % 2:
        points.append(
            SharpPoint(
                dimensions.rows + 2,
                Fraction(dimensions.columns, 4) + Fraction(1, 3),
                0,
            )
        )
    x_order = sorted(points, key=lambda point: (point.x, -point.colour * point.y, point.colour))
    y_order = sorted(points, key=lambda point: (point.y, point.colour * point.x, point.colour))
    ranks = {point: index for index, point in enumerate(y_order)}
    if len(x_order) != order or len(ranks) != order:
        raise AssertionError("Sigma_N point construction has the wrong cardinality")
    return x_order, ranks, dimensions


def sharp_permutation(order: int) -> tuple[int, ...]:
    points, ranks, _ = sharp_point_orders(order)
    result = tuple(ranks[point] for point in points)
    if sorted(result) != list(range(order)):
        raise AssertionError("Sigma_N does not define a permutation")
    return result


def even_limiting_four_vector() -> dict[tuple[int, ...], QuadraticFive]:
    """Return the exact aspect-kappa vector normalized by ``N^3``."""

    mean = Fraction(4, 3)
    result: dict[tuple[int, ...], QuadraticFive] = {}
    for pattern in all_patterns(4):
        t_x, t_y, _, _, interaction = _local_statistics(pattern)
        h_value = (
            KAPPA_INVERSE * QuadraticFive.scalar(Fraction(t_x) - mean)
            + QuadraticFive.scalar(Fraction(1) - Fraction(4, 3) * interaction)
            + KAPPA * QuadraticFive.scalar(Fraction(t_y) - mean)
        )
        result[pattern] = h_value.divide_scalar(96)
    return result


def odd_limiting_four_vector() -> dict[tuple[int, ...], QuadraticFive]:
    """Return the exact limiting odd-order centered profile vector."""

    result: dict[tuple[int, ...], QuadraticFive] = {}
    even = even_limiting_four_vector()
    delta = Fraction(3, 10)
    v = Fraction(1, 4)
    for pattern, base in even.items():
        t = pattern[-1] + 1
        shifted = (
            Fraction(2 * delta - 1, 36) if t == 1 else
            Fraction(1 - 2 * delta, 36) if t == 4 else
            Fraction(0)
        )
        unpaired = (
            v ** (t - 1) * (1 - v) ** (4 - t)
            / (6 * factorial(t - 1) * factorial(4 - t))
            - Fraction(1, 144)
        )
        result[pattern] = base + QuadraticFive.scalar(shifted + unpaired)
    return result


def maximum_absolute(
    values: dict[tuple[int, ...], QuadraticFive],
) -> tuple[QuadraticFive, tuple[tuple[int, ...], ...]]:
    maximum = max(value.absolute() for value in values.values())
    patterns = tuple(
        pattern for pattern, value in values.items()
        if value.absolute() == maximum
    )
    return maximum, patterns


def grouped_odd_table() -> dict[QuadraticFive, tuple[tuple[int, ...], ...]]:
    groups: dict[QuadraticFive, list[tuple[int, ...]]] = {}
    for pattern, value in odd_limiting_four_vector().items():
        groups.setdefault(value, []).append(pattern)
    return {value: tuple(patterns) for value, patterns in groups.items()}
