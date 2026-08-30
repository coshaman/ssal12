from dataclasses import dataclass


@dataclass(frozen=True)
class Point:
    x: int
    y: int
    color: int


def points_for(m: int, colors=(-1, 1), x_tie_mode="signed", y_tie_mode="signed"):
    """Return points in exact X-order and their exact Y-order ranks."""
    points = [Point(x, y, c) for x in range(1, m + 1)
              for y in range(1, m + 1) for c in colors]

    def x_key(p):
        tie = -p.color * p.y if x_tie_mode == "signed" else p.y
        return (p.x, tie, p.color)

    def y_key(p):
        tie = p.color * p.x if y_tie_mode == "signed" else p.x
        return (p.y, tie, p.color)

    x_order = sorted(points, key=x_key)
    y_order = sorted(points, key=y_key)
    ranks = {p: i + 1 for i, p in enumerate(y_order)}
    return x_order, ranks


def permutation(m: int, **kwargs):
    ordered, ranks = points_for(m, **kwargs)
    return ordered, [ranks[p] for p in ordered]

