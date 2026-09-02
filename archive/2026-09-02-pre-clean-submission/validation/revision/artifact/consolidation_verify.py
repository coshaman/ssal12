"""Independent exact checks for material consolidated into ssal12.

The module uses only the Python standard library.  It reconstructs the
relevant permutations from rank keys and never imports the production
constructor.
"""
from __future__ import annotations

import json
from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations
from math import comb, factorial, gcd, isqrt


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def standardize(values: tuple[int, ...]) -> tuple[int, ...]:
    rank = {value: i + 1 for i, value in enumerate(sorted(values))}
    return tuple(rank[value] for value in values)


def profile_from_orders(
    first: tuple[str, ...], second: tuple[str, ...], k: int
) -> Counter[tuple[int, ...]]:
    require(set(first) == set(second), "the two orders must use the same labels")
    second_rank = {label: i for i, label in enumerate(second)}
    result: Counter[tuple[int, ...]] = Counter(
        {pattern: 0 for pattern in permutations(range(1, k + 1))}
    )
    for chosen in combinations(first, k):
        result[standardize(tuple(second_rank[label] for label in chosen))] += 1
    require(sum(result.values()) == comb(len(first), k), "profile mass mismatch")
    return result


def check_packet_adjacent_swap() -> int:
    checks = 0
    for size in range(4, 9):
        labels = tuple(f"v{i}" for i in range(size))
        second = tuple(reversed(labels))
        for position in range(size - 1):
            swapped = list(labels)
            swapped[position], swapped[position + 1] = (
                swapped[position + 1],
                swapped[position],
            )
            for k in range(2, min(5, size) + 1):
                left = profile_from_orders(labels, second, k)
                right = profile_from_orders(tuple(swapped), second, k)
                bound = comb(size - 2, k - 2)
                require(
                    max(abs(left[p] - right[p]) for p in left) <= bound,
                    f"packet adjacent-swap bound failed at size={size}, k={k}",
                )
                checks += 1
    return checks


def two_sheet_orders(
    rows: int, columns: int, selector: tuple[int, ...]
) -> tuple[tuple[str, ...], tuple[str, ...]]:
    points: list[tuple[str, tuple[int, int, int], tuple[int, int, int]]] = []
    selected = set(selector)
    for x in range(1, rows + 1):
        for y in range(1, columns + 1):
            for colour in (0, 1):
                label = f"c:{x}:{y}:{colour}"
                x_key = (x, colour, -y if colour == 0 else y)
                y_key = (y, 0 if colour == 1 else 1, -x if colour == 1 else x)
                points.append((label, x_key, y_key))
    for y in sorted(selected):
        for colour in (0, 1):
            label = f"b:{y}:{colour}"
            x_key = (rows + 1, colour, -y if colour == 0 else y)
            y_key = (
                y,
                0 if colour == 1 else 1,
                -(rows + 1) if colour == 1 else rows + 1,
            )
            points.append((label, x_key, y_key))
    first = tuple(label for label, *_ in sorted(points, key=lambda item: item[1]))
    second = tuple(label for label, *_ in sorted(points, key=lambda item: item[2]))
    return first, second


def check_selector_transport() -> int:
    checks = 0
    for rows, columns in ((2, 4), (3, 5)):
        for r in (1, 2):
            selectors = list(combinations(range(1, columns + 1), r))
            for left_selector, right_selector in zip(selectors, selectors[1:]):
                left_orders = two_sheet_orders(rows, columns, left_selector)
                right_orders = two_sheet_orders(rows, columns, right_selector)
                matching_cost = sum(
                    abs(x - y) for x, y in zip(left_selector, right_selector)
                )
                size = len(left_orders[0])
                for k in range(2, min(4, size) + 1):
                    left = profile_from_orders(*left_orders, k)
                    right = profile_from_orders(*right_orders, k)
                    bound = 8 * (rows + 1) * comb(size - 2, k - 2) * matching_cost
                    require(
                        max(abs(left[p] - right[p]) for p in left) <= bound,
                        "selector-transport envelope failed",
                    )
                    checks += 1
    return checks


def serpentine_points(rows: int, columns: int) -> list[tuple[int, int, int, int]]:
    points = []
    for row in range(1, rows + 1):
        for column in range(1, columns + 1):
            x = columns * (row - 1) + (
                columns - column + 1 if row % 2 else column
            )
            y = rows * (column - 1) + (
                rows - row + 1 if column % 2 else row
            )
            points.append((x, y, row, column))
    return points


def induced_pattern(chosen: tuple[tuple[int, ...], ...]) -> tuple[int, ...]:
    ordered = sorted(chosen, key=lambda point: point[0])
    y_rank = {y: rank for rank, y in enumerate(sorted(point[1] for point in chosen))}
    return tuple(y_rank[point[1]] for point in ordered)


def serpentine_defect_one_formula(
    rows: int, columns: int, k: int
) -> dict[tuple[int, ...], int]:
    result: dict[tuple[int, ...], int] = {}
    for pattern in permutations(range(k)):
        row_total = 0
        for t in range(k - 1):
            needs_ascent = pattern[t] < pattern[t + 1]
            for row in range(1, rows + 1):
                available = comb(row - 1, t) * comb(rows - row, k - 2 - t)
                if (row % 2 == 0) == needs_ascent:
                    row_total += available
        row_total *= comb(columns, k)

        inverse = [0] * k
        for position, value in enumerate(pattern):
            inverse[value] = position
        column_total = 0
        for t in range(k - 1):
            needs_ascent = inverse[t] < inverse[t + 1]
            for column in range(1, columns + 1):
                available = comb(column - 1, t) * comb(
                    columns - column, k - 2 - t
                )
                if (column % 2 == 0) == needs_ascent:
                    column_total += available
        column_total *= comb(rows, k)
        result[pattern] = row_total + column_total
    return result


def check_serpentine_defect_one() -> int:
    checks = 0
    for rows, columns, k in ((4, 5, 3), (5, 5, 4), (5, 6, 4)):
        observed = {pattern: 0 for pattern in permutations(range(k))}
        for chosen in combinations(serpentine_points(rows, columns), k):
            defect = 2 * k - len({p[2] for p in chosen}) - len(
                {p[3] for p in chosen}
            )
            if defect == 1:
                zero_based = induced_pattern(chosen)
                observed[zero_based] += 1
        expected = serpentine_defect_one_formula(rows, columns, k)
        require(observed == expected, "serpentine defect-one formula mismatch")
        checks += 1
    return checks


def check_controller_envelope() -> int:
    """Pin the exact inequalities behind the complementary 7/6 envelope."""
    checks = 0
    for half_order in range(4, 10_001):
        a = isqrt(half_order)
        b = half_order // a
        r = half_order - a * b
        require(0 <= r < a and a <= b <= a + 2, "canonical shape mismatch")
        for u, v in ((a, b), (a + 1, b)):
            coefficient = (
                Fraction(u, 3 * v)
                + Fraction(v, 3 * u)
                + Fraction((u - 1) * (v - 1), 2 * u * v)
            )
            require(
                coefficient <= Fraction(7, 6),
                "controller coefficient exceeds 7/6",
            )
        order = 2 * half_order
        endpoint_order = 2 * b * (a + 1)
        require(
            (endpoint_order - order) ** 2 <= 4 * order,
            "endpoint envelope mismatch",
        )
        require(
            4 * r * (b - r) <= b * b <= endpoint_order,
            "sharp strip interaction envelope mismatch",
        )
        checks += 1

    for k in range(2, 1001):
        falling_three = k * (k - 1) * (k - 2)
        falling_two = k * (k - 1)
        require(
            Fraction(7, 6) * falling_three + 3 * falling_two + k + 1
            <= Fraction(7, 6) * k**3,
            "controller/padding coefficient envelope mismatch",
        )
        checks += 1
    return checks


def complete_square_points(side: int) -> tuple[tuple[int, int, int], ...]:
    points = []
    for x in range(1, side + 1):
        for y in range(1, side + 1):
            for colour in (0, 1):
                points.append((x, y, colour))
    return tuple(points)


def square_orders(side: int) -> tuple[tuple[str, ...], tuple[str, ...]]:
    points = []
    for x, y, colour in complete_square_points(side):
        label = f"{x}:{y}:{colour}"
        x_key = (x, colour, -y if colour == 0 else y)
        y_key = (y, 0 if colour == 1 else 1, -x if colour == 1 else x)
        points.append((label, x_key, y_key))
    return (
        tuple(label for label, *_ in sorted(points, key=lambda item: item[1])),
        tuple(label for label, *_ in sorted(points, key=lambda item: item[2])),
    )


def square_increasing_formula(side: int, k: int) -> int:
    total = 0
    for h in range(k):
        for v in range(k - h):
            d = k - 1 - h - v
            total += (
                2 ** (k - h - v)
                * factorial(k - 1)
                // (factorial(h) * factorial(v) * factorial(d))
                * comb(side, k - v)
                * comb(side, k - h)
            )
    return total


def check_square_obstruction_formula() -> int:
    checks = 0
    for side, k in ((3, 3), (3, 4), (4, 3), (4, 4)):
        first, second = square_orders(side)
        profile = profile_from_orders(first, second, k)
        identity = tuple(range(1, k + 1))
        require(
            profile[identity] == square_increasing_formula(side, k),
            f"square increasing formula mismatch at side={side}, k={k}",
        )
        checks += 1
    return checks


def check_mechanical_earthmover_identity() -> int:
    checks = 0
    for columns in range(2, 501):
        for remainder in range(columns):
            earthmover = sum(
                abs(
                    Fraction((remainder * z) // columns, 1)
                    - Fraction(remainder * z, columns)
                )
                for z in range(1, columns)
            )
            expected = Fraction(columns - gcd(columns, remainder), 2)
            require(
                earthmover == expected,
                f"mechanical earthmover mismatch at b={columns}, r={remainder}",
            )
            checks += 1
    return checks


def check_packet_support_interpolation() -> int:
    """Enumerate the packet interpolation bound pattern by pattern."""

    rows, packet_count, packet_size = 2, 3, 2
    full_selector = tuple(range(1, packet_count + 1))
    full_size = len(two_sheet_orders(rows, packet_count, full_selector)[0])
    checks = 0
    for k in range(2, 5):
        profiles: dict[int, Counter[tuple[int, ...]]] = {}
        for mask in range(1 << packet_count):
            selector = tuple(
                position + 1
                for position in range(packet_count)
                if mask & (1 << position)
            )
            profiles[mask] = profile_from_orders(
                *two_sheet_orders(rows, packet_count, selector), k
            )
        empty_profile = profiles[0]
        full_profile = profiles[(1 << packet_count) - 1]
        patterns = tuple(empty_profile)
        for pattern in patterns:
            one_packet_density = {
                position: Fraction(
                    profiles[1 << (position - 1)][pattern]
                    - empty_profile[pattern],
                    packet_size,
                )
                for position in full_selector
            }
            lipschitz = max(
                Fraction(
                    abs(one_packet_density[left] - one_packet_density[right]),
                    right - left,
                )
                for left in full_selector
                for right in full_selector
                if left < right
            )
            for mask, profile in profiles.items():
                selected = {
                    position + 1
                    for position in range(packet_count)
                    if mask & (1 << position)
                }
                selected_count = len(selected)
                alpha = Fraction(selected_count, packet_count)
                earthmover = packet_size * sum(
                    abs(
                        Fraction(
                            sum(position <= cut for position in selected), 1
                        )
                        - alpha * cut
                    )
                    for cut in range(1, packet_count)
                )
                e2_selected = packet_size**2 * comb(selected_count, 2)
                e2_full = packet_size**2 * comb(packet_count, 2)
                interaction = max(
                    abs(Fraction(e2_selected) - alpha * e2_full),
                    abs(
                        Fraction(e2_full - e2_selected)
                        - (1 - alpha) * e2_full
                    ),
                )
                interpolated = (
                    (1 - alpha) * empty_profile[pattern]
                    + alpha * full_profile[pattern]
                )
                bound = lipschitz * earthmover + interaction * comb(
                    full_size - 2, k - 2
                )
                require(
                    abs(Fraction(profile[pattern]) - interpolated) <= bound,
                    "pattern-specific packet interpolation bound failed",
                )
                checks += 1
    return checks


def main() -> None:
    checks = {
        "controller_envelope": check_controller_envelope(),
        "mechanical_earthmover": check_mechanical_earthmover_identity(),
        "packet_support_interpolation": check_packet_support_interpolation(),
        "packet_adjacent_swap": check_packet_adjacent_swap(),
        "selector_transport": check_selector_transport(),
        "serpentine_defect_one": check_serpentine_defect_one(),
        "square_obstruction_formula": check_square_obstruction_formula(),
    }
    print(json.dumps({"status": "PASS", "checks": checks}, sort_keys=True))


if __name__ == "__main__":
    main()
