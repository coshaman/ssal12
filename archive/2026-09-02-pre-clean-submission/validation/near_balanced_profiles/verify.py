from collections import Counter
from itertools import combinations

from .signed_grid import permutation


def build_permutation(m, **kwargs):
    return permutation(m, **kwargs)


def pattern(values):
    order = {v: i + 1 for i, v in enumerate(sorted(values))}
    return tuple(order[v] for v in values)


def enumerate_profiles(m, k, *, colors=(-1, 1), x_tie_mode="signed",
                       y_tie_mode="signed"):
    points, _ = build_permutation(m, colors=colors,
                                  x_tie_mode=x_tie_mode,
                                  y_tie_mode=y_tie_mode)
    ranks = {p: i + 1 for i, p in enumerate(
        sorted(points, key=lambda p: (
            p.y,
            p.color * p.x if y_tie_mode == "signed" else p.x,
            p.color)))}
    profiles = {0: Counter(), 1: Counter(), 2: Counter()}
    for chosen in combinations(points, k):
        xs = len({p.x for p in chosen})
        ys = len({p.y for p in chosen})
        defect = 2 * k - xs - ys
        key = pattern([ranks[p] for p in chosen])
        profiles[min(defect, 2)][key] += 1
    return profiles


def mutation_variants():
    return {
        "remove_one_colour": {"colors": (1,)},
        "wrong_x_tie_sign": {"x_tie_mode": "same"},
        "one_sided_epsilon": {"colors": (1,)},
        "wrong_y_tie": {"y_tie_mode": "same"},
    }
