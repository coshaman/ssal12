"""Validation oracles for the bounded-padding four-pattern family.

The manuscript proves the asymptotic statements.  This module keeps the finite
construction executable with exact integer/rational arithmetic, and represents
``3-sqrt(5)`` as an element of ``Q(sqrt(5))`` so that the dimension search does
not depend on floating-point rounding.
"""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from math import comb, floor, isqrt
from typing import Mapping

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


# The aspect is rational, while the independent row-density target remains the
# irrational rotation used by the row selector.
ASPECT = Fraction(3, 2)
KAPPA = QuadraticFive(Fraction(3), Fraction(-1))
ROW_SLOPE = KAPPA
PADDING_DELTA = Fraction(109, 288)
PADDING_COUNTS = {0: 4, 1: 3}  # order parity: even -> four, odd -> three
BETA = (Fraction(-14, 1728), Fraction(3, 1728), Fraction(1, 1728), Fraction(10, 1728))


@dataclass(frozen=True)
class SharpDimensions:
    """The selected ``a x b`` core dimensions for ``E`` cells.

    ``search_start`` is the exact ``B=floor(sqrt(2E/3))`` and
    ``search_length`` is ``ceil(B**(2/3))``.  The chosen ``columns`` is always
    in the inclusive public search window.
    """

    cells: int
    rows: int
    columns: int
    remainder: int
    search_start: int
    search_length: int

    @property
    def base(self) -> int:
        return self.search_start

    @property
    def window(self) -> int:
        return self.search_length

    @property
    def row_distance(self) -> QuadraticFive:
        return circular_distance(self.remainder, self.columns)


@dataclass(frozen=True)
class SharpPoint:
    x: int
    y: Fraction
    colour: int


@dataclass(frozen=True)
class IsolatedRoot:
    """A real algebraic root certified by a rational sign-change interval."""

    coefficients: tuple[int, ...]
    lower: Fraction
    upper: Fraction

    def evaluate(self, value: Fraction) -> Fraction:
        result = Fraction(0)
        for coefficient in self.coefficients:
            result = result * value + coefficient
        return result

    def floor_scaled(self, scale: int) -> int:
        """Return ``floor(scale * root)`` by exact interval bisection."""

        if scale <= 0:
            raise ValueError("scale must be positive")
        lower, upper = self.lower, self.upper
        lower_value = self.evaluate(lower)
        upper_value = self.evaluate(upper)
        if lower_value == 0 or upper_value == 0 or lower_value * upper_value >= 0:
            raise AssertionError("root interval must have a strict sign change")
        for _ in range(128 + 4 * scale.bit_length()):
            lower_floor = floor(lower * scale)
            upper_floor = floor(upper * scale)
            if lower_floor == upper_floor:
                return lower_floor
            middle = (lower + upper) / 2
            middle_value = self.evaluate(middle)
            if middle_value == 0:
                return floor(middle * scale)
            if lower_value * middle_value < 0:
                upper, upper_value = middle, middle_value
            else:
                lower, lower_value = middle, middle_value
        raise AssertionError("root interval did not isolate a scaled floor")


M3_POLYNOMIAL = (432, -648, 276, -31)
M4_POLYNOMIAL = (54000, -108000, 72750, -18875, 1458)
M3_ROOT_INTERVALS = (
    (Fraction(177, 1000), Fraction(178, 1000)),
    (Fraction(479, 1000), Fraction(480, 1000)),
    (Fraction(843, 1000), Fraction(844, 1000)),
)
M4_ROOT_INTERVALS = (
    (Fraction(1324, 10000), Fraction(1325, 10000)),
    (Fraction(3865, 10000), Fraction(3867, 10000)),
    (Fraction(5956, 10000), Fraction(5958, 10000)),
    (Fraction(8852, 10000), Fraction(8853, 10000)),
)


def padding_roots(count: int) -> tuple[IsolatedRoot, ...]:
    """Return the certified roots used by the ``count``-point padding."""

    if count == 3:
        polynomial, intervals = M3_POLYNOMIAL, M3_ROOT_INTERVALS
    elif count == 4:
        polynomial, intervals = M4_POLYNOMIAL, M4_ROOT_INTERVALS
    else:
        raise ValueError("the active family has three odd or four even points")
    return tuple(IsolatedRoot(polynomial, lower, upper) for lower, upper in intervals)


def padding_polynomial(count: int) -> tuple[int, ...]:
    """Return the integer polynomial defining the selected padding roots."""

    if count == 3:
        return M3_POLYNOMIAL
    if count == 4:
        return M4_POLYNOMIAL
    raise ValueError("the active family has three odd or four even points")


def padding_bernstein_sums(count: int) -> tuple[Fraction, ...]:
    """Return ``sum_j B_{3,s}(v_j)`` for ``s=0,...,3`` exactly.

    The values are obtained from Newton sums of the defining polynomial, not
    from numerical root approximations.
    """

    if count not in (3, 4):
        raise ValueError("the active family has three odd or four even points")
    coefficients = padding_polynomial(count)
    monic = [Fraction(value, coefficients[0]) for value in coefficients]
    powers: list[Fraction] = []
    for degree in range(1, 4):
        newton_sum = sum(
            monic[index] * powers[degree - index - 1]
            for index in range(1, degree)
        )
        newton_sum += degree * monic[degree]
        powers.append(-newton_sum)
    power_one, power_two, power_three = powers
    return (
        Fraction(count) - 3 * power_one + 3 * power_two - power_three,
        3 * (power_one - 2 * power_two + power_three),
        3 * (power_two - power_three),
        Fraction(count)
        - (
            Fraction(count) - 3 * power_one + 3 * power_two - power_three
        )
        - 3 * (power_one - 2 * power_two + power_three)
        - 3 * (power_two - power_three),
    )


def circular_distance(
    remainder: int,
    columns: int,
    target: QuadraticFive = ROW_SLOPE,
) -> QuadraticFive:
    """Return the exact circular distance of ``remainder/columns`` to ``target``."""

    if columns <= 0 or not (0 <= remainder < columns):
        raise ValueError("remainder must lie in [0, columns)")
    direct = (QuadraticFive.scalar(Fraction(remainder, columns)) - target).absolute()
    wrapped = (QuadraticFive.scalar(1) - direct).absolute()
    return direct if direct < wrapped else wrapped


def shifted_partial_columns(
    columns: int,
    remainder: int,
    delta: Fraction,
) -> tuple[int, ...]:
    """Return the exact shifted mechanical set ``R_delta``."""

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
    """Return ``floor(value ** (1/3))`` without floating-point rounding."""

    low = 0
    high = 1 << ((value.bit_length() + 2) // 3)
    while low + 1 < high:
        middle = (low + high) // 2
        if middle**3 <= value:
            low = middle
        else:
            high = middle
    return low


def _ceil_cube_root(value: int) -> int:
    root = _integer_cube_root(value)
    return root if root**3 == value else root + 1


def dimension_search_base(cells: int) -> int:
    """Return the exact ``B=floor(sqrt(2*cells/3))``."""

    if cells < 2:
        raise ValueError("the generalized search requires E >= 2")
    low, high = 0, isqrt(2 * cells) + 2
    while low + 1 < high:
        middle = (low + high) // 2
        if 3 * middle * middle <= 2 * cells:
            low = middle
        else:
            high = middle
    return low


def dimension_search_window(base: int) -> int:
    """Return the exact public window ``ceil(base**(2/3))``."""

    if base < 1:
        raise ValueError("search base must be positive")
    return _ceil_cube_root(base * base)


def sharp_dimensions(cells: int) -> SharpDimensions:
    """Select dimensions by the exact generalized independent-target search."""

    base = dimension_search_base(cells)
    window = dimension_search_window(base)
    best: tuple[QuadraticFive, int, int, int] | None = None
    for columns in range(base, base + window + 1):
        rows, remainder = divmod(cells, columns)
        score = circular_distance(remainder, columns)
        candidate = (score, columns, rows, remainder)
        if best is None or score < best[0] or (score == best[0] and columns < best[1]):
            best = candidate
    assert best is not None
    _, columns, rows, remainder = best
    return SharpDimensions(cells, rows, columns, remainder, base, window)


def _fallback_point_orders(
    order: int,
) -> tuple[list[SharpPoint], dict[SharpPoint, int], None]:
    values = universal_permutation(order)
    points = [
        SharpPoint(index + 1, Fraction(value + 1), 0)
        for index, value in enumerate(values)
    ]
    return points, {point: point.y.numerator - 1 for point in points}, None


def _padding_count(order: int) -> int:
    return PADDING_COUNTS[order % 2]


def sharp_point_orders(
    order: int,
) -> tuple[list[SharpPoint], dict[SharpPoint, int], SharpDimensions | None]:
    """Return the point orders defining the new all-size ``Sigma_N``.

    Even orders use four rightmost points and odd orders use three.  A finite
    fallback to the established permutation is used for tiny sizes and for the
    exceptional search outputs with zero remainder.
    """

    if order <= 0:
        raise ValueError("order must be positive")
    padding_count = _padding_count(order)
    if order < 101:
        return _fallback_point_orders(order)

    cells = (order - padding_count) // 2
    try:
        dimensions = sharp_dimensions(cells)
    except ValueError:
        return _fallback_point_orders(order)
    if dimensions.remainder == 0:
        points, _, _ = _fallback_point_orders(order)
        return points, {point: point.y.numerator - 1 for point in points}, dimensions

    selected = shifted_partial_columns(
        dimensions.columns,
        dimensions.remainder,
        PADDING_DELTA,
    )
    cells_in_core = [
        (x, Fraction(y))
        for x in range(1, dimensions.rows + 1)
        for y in range(1, dimensions.columns + 1)
    ]
    cells_in_core.extend(
        (dimensions.rows + 1, Fraction(y)) for y in selected
    )
    points = [
        SharpPoint(x, y, colour)
        for x, y in cells_in_core
        for colour in (-1, 1)
    ]
    roots = padding_roots(padding_count)
    for index, root in enumerate(roots, start=1):
        points.append(
            SharpPoint(
                dimensions.rows + 1 + index,
                Fraction(
                    root.floor_scaled(dimensions.columns) * (padding_count + 1) + index,
                    padding_count + 1,
                ),
                0,
            )
        )

    x_order = sorted(
        points,
        key=lambda point: (point.x, -point.colour * point.y, point.colour),
    )
    y_order = sorted(
        points,
        key=lambda point: (point.y, point.colour * point.x, point.colour),
    )
    ranks = {point: index for index, point in enumerate(y_order)}
    if len(x_order) != order or len(ranks) != order:
        raise AssertionError("Sigma_N point construction has the wrong cardinality")
    padding_y = [point.y for point in points if point.colour == 0]
    if (
        len(set(padding_y)) != padding_count
        or any(value.denominator == 1 for value in padding_y)
        or any(value in {Fraction(y) for y in range(1, dimensions.columns + 1)} for value in padding_y)
    ):
        raise AssertionError("padding Y coordinates must be distinct and nonintegral")
    return x_order, ranks, dimensions


def sharp_permutation(order: int) -> tuple[int, ...]:
    """Return the new bounded-padding permutation in zero-based values."""

    points, ranks, _ = sharp_point_orders(order)
    result = tuple(ranks[point] for point in points)
    if sorted(result) != list(range(order)):
        raise AssertionError("Sigma_N does not define a permutation")
    return result


def core_four_vector(
    aspect: Fraction = ASPECT,
) -> dict[tuple[int, ...], Fraction]:
    """Return ``h_{4,tau}(aspect)/96`` for all 24 patterns."""

    if not isinstance(aspect, Fraction) or aspect <= 0:
        raise ValueError("aspect must be a positive Fraction")
    mean = Fraction(4, 3)
    result: dict[tuple[int, ...], Fraction] = {}
    for pattern in all_patterns(4):
        t_x, t_y, _, _, interaction = _local_statistics(pattern)
        h_value = (
            Fraction(t_x) / aspect
            - mean / aspect
            + 1
            - Fraction(4, 3) * interaction
            + aspect * (Fraction(t_y) - mean)
        )
        result[pattern] = h_value / 96
    return result


def bounded_padding_four_vector(
    aspect: Fraction = ASPECT,
) -> dict[tuple[int, ...], Fraction]:
    """Return the exact new limiting vector for either parity."""

    result = core_four_vector(aspect)
    if aspect != ASPECT:
        # The beta ledger is certified only at the selected optimum.
        return result
    return {
        pattern: value + BETA[pattern[-1]]
        for pattern, value in result.items()
    }


def even_limiting_four_vector() -> dict[tuple[int, ...], Fraction]:
    """Compatibility name for the active even limiting vector."""

    return bounded_padding_four_vector()


def odd_limiting_four_vector() -> dict[tuple[int, ...], Fraction]:
    """Compatibility name for the active odd limiting vector."""

    return bounded_padding_four_vector()


def maximum_absolute(
    values: Mapping[tuple[int, ...], Fraction | QuadraticFive],
) -> tuple[Fraction | QuadraticFive, tuple[tuple[int, ...], ...]]:
    """Return the exact maximum absolute value and all attaining patterns."""

    def absolute(value: Fraction | QuadraticFive) -> Fraction | QuadraticFive:
        return value.absolute() if isinstance(value, QuadraticFive) else abs(value)

    maximum = max((absolute(value) for value in values.values()))
    patterns = tuple(
        pattern
        for pattern, value in values.items()
        if absolute(value) == maximum
    )
    return maximum, patterns


def grouped_odd_table() -> dict[Fraction, tuple[tuple[int, ...], ...]]:
    """Group the active odd limiting vector by its exact value."""

    groups: dict[Fraction, list[tuple[int, ...]]] = {}
    for pattern, value in odd_limiting_four_vector().items():
        groups.setdefault(value, []).append(pattern)
    return {value: tuple(patterns) for value, patterns in groups.items()}


def terminal_rank_ranges(
    values: Mapping[tuple[int, ...], Fraction | QuadraticFive],
) -> dict[int, tuple[Fraction | QuadraticFive, Fraction | QuadraticFive]]:
    """Return the exact min/max in each terminal-rank class."""

    result: dict[int, tuple[Fraction | QuadraticFive, Fraction | QuadraticFive]] = {}
    for terminal in range(4):
        class_values = [value for pattern, value in values.items() if pattern[-1] == terminal]
        result[terminal + 1] = (min(class_values), max(class_values))
    return result


def bounded_padding_lower_bound(aspect: Fraction = ASPECT) -> Fraction:
    """Return the all-aspect four-pattern lower bound ``1/96``.

    Every bounded padding and row correction depends only on the terminal rank,
    so the contrast identity in :func:`terminal_contrast` survives unchanged.
    Four terms of absolute value at most ``||L||_infty`` bound its absolute
    value by ``4 ||L||_infty``.
    """

    if not isinstance(aspect, Fraction) or aspect <= 0:
        raise ValueError("aspect must be a positive Fraction")
    return abs(terminal_contrast(aspect)) / 4


def terminal_contrast(aspect: Fraction = ASPECT) -> Fraction:
    """Return the four-pattern contrast used by the all-aspect lower bound.

    For ``A=4213, B=3241, C=1243, D=4321`` the identity is
    ``L_A + L_B - L_C - L_D = 1/24``.  Any correction depending only on the
    terminal rank cancels, including every bounded padding and row shift.
    """

    vector = core_four_vector(aspect)
    pattern = lambda text: tuple(int(value) - 1 for value in text)
    return (
        vector[pattern("4213")]
        + vector[pattern("3241")]
        - vector[pattern("1243")]
        - vector[pattern("4321")]
    )


def exact_beta_ledger() -> tuple[Fraction, ...]:
    """Return ``beta_t`` in the common denominator ``1728``."""

    return tuple(BETA)
