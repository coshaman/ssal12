"""Exact validation oracles for the interior-insertion four-pattern family.

The manuscript supplies the proof.  This module keeps the selected finite
witness and the dimension search executable with integer/rational arithmetic.
The active padding has more than a billion points, so the witness is exposed
as a compressed multiplicity table; explicit active-order materialization is
rejected rather than silently allocating that table's expansion.
"""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from functools import lru_cache
from math import comb, floor, isqrt
from typing import Iterator, Mapping

from .construction import permutation as universal_permutation
from .profiles import _local_statistics, all_patterns


@dataclass(frozen=True)
class QuadraticFive:
    """An exact number of the form ``rational + radical * sqrt(5)``."""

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
        """Return the exact sign without converting to floating point."""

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


# ---------------------------------------------------------------------------
# Selected witness constants.  Keep this block isolated: changing witnesses
# must not require changing the constructor, moment, or profile code below.


@dataclass(frozen=True)
class InteriorWitness:
    q: int
    signed_counts: tuple[tuple[int, ...], ...]
    simpson_multiplier: int
    neutral_weights: tuple[int, ...]
    projected_moments: tuple[tuple[Fraction, ...], ...]
    even_mass: int
    odd_mass: int


INTERIOR_WITNESS = InteriorWitness(
    q=36,
    signed_counts=(
        (8462, 128983, 25205, -8181),
        (2843, -484704, -702, 1848),
        (-132861, 899370, -400410, 133470),
        (-28585, -76296, -110058, 41616),
    ),
    simpson_multiplier=100103,
    neutral_weights=(1, 2, 3, 2, 1),
    projected_moments=(
        (Fraction(5, 32), Fraction(1, 8), Fraction(-5, 32), Fraction(-1, 8)),
        (Fraction(0), Fraction(-1, 32), Fraction(1, 16), Fraction(-1, 32)),
        (Fraction(-3, 32), Fraction(0), Fraction(3, 32), Fraction(0)),
        (Fraction(-1, 16), Fraction(-3, 32), Fraction(0), Fraction(5, 32)),
    ),
    even_mass=1167601392,
    odd_mass=1167601473,
)

INTERIOR_Q = INTERIOR_WITNESS.q
INTERIOR_SIGNED_COUNTS = INTERIOR_WITNESS.signed_counts
INTERIOR_SIMPSON_MULTIPLIER = INTERIOR_WITNESS.simpson_multiplier
INTERIOR_NEUTRAL_WEIGHTS = INTERIOR_WITNESS.neutral_weights
INTERIOR_TARGET_MOMENTS = INTERIOR_WITNESS.projected_moments
INTERIOR_PADDING_MASS = {
    0: INTERIOR_WITNESS.even_mass,
    1: INTERIOR_WITNESS.odd_mass,
}

# Active-family constants.
ASPECT = Fraction(1)
THETA = ASPECT
KAPPA = QuadraticFive(Fraction(3), Fraction(-1))  # 3 - sqrt(5)
ROW_SLOPE = KAPPA
PADDING_DELTA = Fraction(1, 2)
PADDING_COUNTS = dict(INTERIOR_PADDING_MASS)

CONTRAST_WEIGHTS: dict[str, int] = {
    "1342": 1,
    "1423": 1,
    "3241": 1,
    "4213": 1,
    "1243": -2,
    "3412": -1,
    "4321": -1,
}

# C = 32 * the projected moment matrix.  It is derived from the selected
# certificate and is used only to make the 24-entry ledger easy to audit.
INTERIOR_CORRECTION_UNITS = tuple(
    tuple(int(value * 32) for value in row) for row in INTERIOR_TARGET_MOMENTS
)


@dataclass(frozen=True)
class SharpDimensions:
    """The selected ``a x b`` core dimensions for ``E`` cells."""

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
    x: Fraction
    y: Fraction
    colour: int


@dataclass(frozen=True)
class PaddingAtom:
    """One compressed insertion location and its integer multiplicity."""

    u: Fraction
    v: Fraction
    multiplicity: int


@dataclass(frozen=True)
class PaddingSpan:
    """A compressed atom's globally assigned insertion-index interval."""

    atom: PaddingAtom
    first_index: int
    last_index: int


@dataclass(frozen=True)
class SharpFamilySpec:
    """The non-materialized specification of one ``Sigma_N`` order."""

    order: int
    parity: int
    padding_mass: int
    core_size: int
    dimensions: SharpDimensions | None
    fallback: bool

    @property
    def active(self) -> bool:
        return not self.fallback


# ---------------------------------------------------------------------------
# Exact selectors and boundary quantities.


def circular_distance(
    remainder: int,
    columns: int,
    target: QuadraticFive = ROW_SLOPE,
) -> QuadraticFive:
    """Return the exact distance of ``remainder/columns`` to ``target`` modulo 1."""

    if columns <= 0 or not (0 <= remainder < columns):
        raise ValueError("remainder must lie in [0, columns)")
    difference = QuadraticFive.scalar(Fraction(remainder, columns)) - target
    direct = difference.absolute()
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
    """Return ``floor(value ** (1/3))`` without floating-point arithmetic."""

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
    """Return the exact selected-family base ``B=isqrt(E)``."""

    if cells < 1:
        raise ValueError("the dimension search requires E >= 1")
    return isqrt(cells)


def dimension_search_window(base: int) -> int:
    """Return the exact public window ``ceil(base**(2/3))``."""

    if base < 1:
        raise ValueError("search base must be positive")
    return _ceil_cube_root(base * base)


def sharp_dimensions(cells: int) -> SharpDimensions:
    """Select ``a,b,r`` by the exact circular search in the public window."""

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


# ---------------------------------------------------------------------------
# Compressed witness and exact moments.


def _check_parity(parity: int) -> int:
    if parity not in (0, 1):
        raise ValueError("parity must be 0 (even) or 1 (odd)")
    return parity


def composite_simpson_weights(q: int = INTERIOR_Q) -> tuple[int, ...]:
    """Return the integer Simpson weights on ``0/q,...,q/q``."""

    if q <= 0 or q % 2:
        raise ValueError("composite Simpson requires a positive even q")
    return tuple(
        1 if index in (0, q) else 4 if index % 2 else 2
        for index in range(q + 1)
    )


def signed_witness_counts() -> dict[tuple[Fraction, Fraction], int]:
    """Return the signed 4-by-4 witness as a coordinate-count map."""

    q = INTERIOR_WITNESS.q
    return {
        (Fraction(i, q), Fraction(j, q)): INTERIOR_WITNESS.signed_counts[i][j]
        for i in range(4)
        for j in range(4)
        if INTERIOR_WITNESS.signed_counts[i][j]
    }


def compressed_padding_counts(
    parity: int,
) -> dict[tuple[Fraction, Fraction], int]:
    """Return nonnegative insertion multiplicities without expanding points."""

    parity = _check_parity(parity)
    q = INTERIOR_WITNESS.q
    weights = composite_simpson_weights(q)
    counts: dict[tuple[Fraction, Fraction], int] = {}

    def add(u: Fraction, v: Fraction, amount: int) -> None:
        key = (u, v)
        counts[key] = counts.get(key, 0) + amount

    for i, weight_i in enumerate(weights):
        for j, weight_j in enumerate(weights):
            add(
                Fraction(i, q),
                Fraction(j, q),
                INTERIOR_WITNESS.simpson_multiplier * weight_i * weight_j,
            )
    for i, row in enumerate(INTERIOR_WITNESS.signed_counts):
        for j, amount in enumerate(row):
            add(Fraction(i, q), Fraction(j, q), amount)
    if parity:
        for i, weight_i in enumerate(INTERIOR_WITNESS.neutral_weights):
            for j, weight_j in enumerate(INTERIOR_WITNESS.neutral_weights):
                add(
                    Fraction(i, 4),
                    Fraction(j, 4),
                    weight_i * weight_j,
                )

    if any(amount <= 0 for amount in counts.values()):
        raise AssertionError("the selected compressed witness is not positive")
    return dict(sorted(counts.items()))


def compressed_padding_atoms(parity: int) -> tuple[PaddingAtom, ...]:
    """Return the lexicographically ordered compressed insertion atoms."""

    return tuple(
        PaddingAtom(u, v, amount)
        for (u, v), amount in compressed_padding_counts(parity).items()
    )


def padding_mass(parity: int) -> int:
    """Return the exact fixed padding cardinality for one parity."""

    parity = _check_parity(parity)
    mass = sum(compressed_padding_counts(parity).values())
    expected = INTERIOR_PADDING_MASS[parity]
    if mass != expected:
        raise AssertionError(f"compressed mass {mass} != recorded mass {expected}")
    return mass


def compressed_padding_spans(parity: int) -> tuple[PaddingSpan, ...]:
    """Assign one global ``j`` interval to every compressed atom."""

    cursor = 0
    spans: list[PaddingSpan] = []
    for atom in compressed_padding_atoms(parity):
        first = cursor + 1
        cursor += atom.multiplicity
        spans.append(PaddingSpan(atom, first, cursor))
    if cursor != padding_mass(parity):
        raise AssertionError("padding spans do not cover the recorded mass")
    return tuple(spans)


def padding_point_at(
    rows: int,
    columns: int,
    parity: int,
    index: int,
) -> SharpPoint:
    """Return one insertion point from the compressed global-index formula."""

    if rows <= 0 or columns <= 0:
        raise ValueError("rows and columns must be positive")
    mass = padding_mass(parity)
    if not 1 <= index <= mass:
        raise IndexError("padding index must lie in [1,m]")
    for span in compressed_padding_spans(parity):
        if span.first_index <= index <= span.last_index:
            atom = span.atom
            offset = Fraction(index, mass + 1)
            return SharpPoint(
                Fraction(floor(atom.u * rows)) + offset,
                Fraction(floor(atom.v * columns)) + offset,
                0,
            )
    raise AssertionError("padding index was not covered by a span")


def iter_padding_points(
    rows: int,
    columns: int,
    parity: int,
) -> Iterator[SharpPoint]:
    """Lazily enumerate insertion points; callers must not exhaust huge masses."""

    mass = padding_mass(parity)
    for span in compressed_padding_spans(parity):
        atom = span.atom
        base_x = floor(atom.u * rows)
        base_y = floor(atom.v * columns)
        for index in range(span.first_index, span.last_index + 1):
            offset = Fraction(index, mass + 1)
            yield SharpPoint(Fraction(base_x) + offset, Fraction(base_y) + offset, 0)


def bernstein3(index: int, value: Fraction) -> Fraction:
    if not 0 <= index <= 3:
        raise ValueError("Bernstein index must lie in [0,3]")
    return Fraction(comb(3, index)) * value**index * (1 - value) ** (3 - index)


def raw_moment_matrix(
    counts: Mapping[tuple[Fraction, Fraction], int],
) -> tuple[tuple[Fraction, ...], ...]:
    """Return the 4-by-4 Bernstein moment matrix of a compressed measure."""

    matrix = [[Fraction(0) for _ in range(4)] for _ in range(4)]
    for (u, v), amount in counts.items():
        for row in range(4):
            for column in range(4):
                matrix[row][column] += (
                    amount * bernstein3(row, u) * bernstein3(column, v)
                )
    return tuple(tuple(row) for row in matrix)


def centered_moment_matrix(
    matrix: tuple[tuple[Fraction, ...], ...],
) -> tuple[tuple[Fraction, ...], ...]:
    """Apply ``P=I-J/4`` on both sides of a 4-by-4 matrix."""

    if len(matrix) != 4 or any(len(row) != 4 for row in matrix):
        raise ValueError("expected a 4-by-4 matrix")
    row_sums = [sum(matrix[row], Fraction(0)) for row in range(4)]
    column_sums = [
        sum((matrix[row][column] for row in range(4)), Fraction(0))
        for column in range(4)
    ]
    total = sum(row_sums, Fraction(0))
    return tuple(
        tuple(
            matrix[row][column]
            - row_sums[row] / 4
            - column_sums[column] / 4
            + total / 16
            for column in range(4)
        )
        for row in range(4)
    )


def signed_projected_moments() -> tuple[tuple[Fraction, ...], ...]:
    """Return ``P A W A^T P`` for the signed witness."""

    return centered_moment_matrix(raw_moment_matrix(signed_witness_counts()))


@lru_cache(maxsize=2)
def projected_padding_moments(
    parity: int,
) -> tuple[tuple[Fraction, ...], ...]:
    """Return centered moments of the full positive compressed padding."""

    _check_parity(parity)
    return centered_moment_matrix(raw_moment_matrix(compressed_padding_counts(parity)))


# ---------------------------------------------------------------------------
# One active construction, with an explicit no-huge-allocation boundary.


def sharp_family_spec(order: int) -> SharpFamilySpec:
    """Return the exact family branch without constructing any points."""

    if order <= 0:
        raise ValueError("order must be positive")
    parity = order % 2
    mass = INTERIOR_PADDING_MASS[parity]
    core_size = order - mass
    if core_size < 100:
        return SharpFamilySpec(order, parity, mass, core_size, None, True)
    if core_size % 2:
        raise AssertionError("parity-matched padding must leave an even core")
    dimensions = sharp_dimensions(core_size // 2)
    return SharpFamilySpec(
        order,
        parity,
        mass,
        core_size,
        dimensions,
        dimensions.remainder == 0,
    )


def _fallback_point_orders(
    order: int,
) -> tuple[list[SharpPoint], dict[SharpPoint, int], None]:
    values = universal_permutation(order)
    points = [
        SharpPoint(Fraction(index + 1), Fraction(value + 1), 0)
        for index, value in enumerate(values)
    ]
    return points, {point: int(point.y) - 1 for point in points}, None


def _materialize_active_point_orders(
    spec: SharpFamilySpec,
) -> tuple[list[SharpPoint], dict[SharpPoint, int], SharpDimensions]:
    """Materialize only if a caller explicitly reaches a feasible small case."""

    assert spec.dimensions is not None and not spec.fallback
    dimensions = spec.dimensions
    selected = shifted_partial_columns(
        dimensions.columns,
        dimensions.remainder,
        PADDING_DELTA,
    )
    points = [
        SharpPoint(Fraction(x), Fraction(y), colour)
        for x in range(1, dimensions.rows + 1)
        for y in range(1, dimensions.columns + 1)
        for colour in (-1, 1)
    ]
    points.extend(
        SharpPoint(Fraction(dimensions.rows + 1), Fraction(y), colour)
        for y in selected
        for colour in (-1, 1)
    )
    points.extend(iter_padding_points(dimensions.rows, dimensions.columns, spec.parity))
    x_order = sorted(
        points,
        key=lambda point: (point.x, -point.colour * point.y, point.colour),
    )
    y_order = sorted(
        points,
        key=lambda point: (point.y, point.colour * point.x, point.colour),
    )
    ranks = {point: index for index, point in enumerate(y_order)}
    if len(x_order) != spec.order or len(ranks) != spec.order:
        raise AssertionError("Sigma_N point construction has the wrong cardinality")
    return x_order, ranks, dimensions


# The selected mass is intentionally too large for explicit construction.  A
# guard prevents a mistaken validation call from attempting a billion-point
# list; all active-branch validation uses sharp_family_spec and compressed data.
MAX_EXPLICIT_ORDER = 200_000


def sharp_point_orders(
    order: int,
) -> tuple[list[SharpPoint], dict[SharpPoint, int], SharpDimensions | None]:
    """Return explicit point orders for fallback cases only.

    The active selected family has fixed mass above ``MAX_EXPLICIT_ORDER``.
    Its exact constructor is represented by :func:`sharp_family_spec` and
    :func:`iter_padding_points`; raising here is deliberate and avoids a
    silent huge allocation.
    """

    spec = sharp_family_spec(order)
    if spec.fallback:
        if order > MAX_EXPLICIT_ORDER:
            raise MemoryError(
                "the Pi_N fallback is exact but too large to materialize; "
                "use sharp_family_spec"
            )
        points, ranks, _ = _fallback_point_orders(order)
        return points, ranks, spec.dimensions
    if order > MAX_EXPLICIT_ORDER:
        raise MemoryError(
            "active Sigma_N is compressed-only; use sharp_family_spec and "
            "compressed_padding_atoms"
        )
    return _materialize_active_point_orders(spec)


def sharp_permutation(order: int) -> tuple[int, ...]:
    """Return the explicit fallback permutation when it is safely materializable."""

    points, ranks, _ = sharp_point_orders(order)
    result = tuple(ranks[point] for point in points)
    if sorted(result) != list(range(order)):
        raise AssertionError("Sigma_N does not define a permutation")
    return result


# ---------------------------------------------------------------------------
# Exact four-pattern limits and the scoped contrast.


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


def insertion_correction(
    pattern: tuple[int, ...],
    parity: int = 0,
) -> Fraction:
    """Return the exact summed ``K_tau`` correction for one pattern."""

    if len(pattern) != 4 or set(pattern) != set(range(4)):
        raise ValueError("pattern must be a zero-based permutation of four values")
    matrix = projected_padding_moments(parity)
    return sum((matrix[row][pattern[row]] for row in range(4)), Fraction(0)) / 36


def interior_limiting_four_vector(
    aspect: Fraction = ASPECT,
    parity: int = 0,
) -> dict[tuple[int, ...], Fraction]:
    """Return the selected exact limiting vector after interior insertion."""

    _check_parity(parity)
    core = core_four_vector(aspect)
    return {
        pattern: value + insertion_correction(pattern, parity)
        for pattern, value in core.items()
    }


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


def grouped_limiting_table() -> dict[Fraction, tuple[tuple[int, ...], ...]]:
    """Group the active limiting vector by exact value."""

    groups: dict[Fraction, list[tuple[int, ...]]] = {}
    for pattern, value in interior_limiting_four_vector().items():
        groups.setdefault(value, []).append(pattern)
    return {value: tuple(patterns) for value, patterns in groups.items()}


def _contrast_pattern(text: str) -> tuple[int, ...]:
    return tuple(int(value) - 1 for value in text)


def seven_pattern_contrast(
    values: Mapping[tuple[int, ...], Fraction] | None = None,
) -> Fraction:
    """Return the seven-pattern contrast, equal to ``1/18`` here."""

    vector = interior_limiting_four_vector() if values is None else values
    return sum(
        (Fraction(weight) * vector[_contrast_pattern(name)]
         for name, weight in CONTRAST_WEIGHTS.items()),
        Fraction(0),
    )


def interior_lower_bound() -> Fraction:
    """Return the contrast lower bound ``(1/18)/8 = 1/144``."""

    return abs(seven_pattern_contrast()) / sum(abs(weight) for weight in CONTRAST_WEIGHTS.values())
