"""Independent audit driver; its checks intentionally do not import proof code."""
import json
import math
from itertools import combinations
from pathlib import Path

from .signed_grid import Point, points_for
from .verify import enumerate_profiles, mutation_variants


def audit_case(m, k):
    layers = enumerate_profiles(m, k)
    good = {d: list(layer.values()) for d, layer in layers.items()}
    all_counts = {}
    for layer in layers.values():
        all_counts.update(layer)
    target = math.comb(2 * m * m, k) / math.factorial(k)
    bad = sum(layers[2].values())
    return {
        "m": m,
        "k": k,
        "N": 2 * m * m,
        "pattern_count": math.factorial(k),
        "defect0_patterns": len(layers[0]),
        "defect0_min_max": [min(good[0]), max(good[0])] if good[0] else [],
        "defect1_patterns": len(layers[1]),
        "defect1_min_max": [min(good[1]), max(good[1])] if good[1] else [],
        "bad_subsets": bad,
        "total_discrepancy": max(abs(v - target) for v in all_counts.values()),
        "bound_holds": max(abs(v - target) for v in all_counts.values()) <= bad,
    }


def structural_audit(m=5):
    points, ranks = points_for(m)
    x_order = sorted(points, key=lambda p: (p.x, -p.color * p.y, p.color))
    y_order = sorted(points, key=lambda p: (p.y, p.color * p.x, p.color))
    eps = 1.0 / (20 * m)
    rotated = [(p.x * math.cos(eps) - p.color * p.y * math.sin(eps),
                p.y * math.cos(eps) + p.color * p.x * math.sin(eps))
               for p in points]
    return {
        "x_order_total": len({(p.x, -p.color * p.y, p.color) for p in points}) == len(points),
        "y_order_total": len({(p.y, p.color * p.x, p.color) for p in points}) == len(points),
        "x_ranks_unique": len(set(ranks.values())) == len(points),
        "geometric_margin_positive": math.cos(eps) - 2 * m * math.sin(eps) > 0,
        "geometric_points_distinct": len(set(rotated)) == len(points),
        "x_order_matches_geometry": [points.index(p) for p in x_order] ==
                                    sorted(range(len(points)), key=lambda i: rotated[i][0]),
        "y_order_matches_geometry": [points.index(p) for p in y_order] ==
                                    sorted(range(len(points)), key=lambda i: rotated[i][1]),
    }


def run():
    cases = [audit_case(3, k) for k in (4, 5, 6)]
    cases += [audit_case(4, k) for k in (4, 5)]
    cases += [audit_case(5, 4), audit_case(5, 5)]
    mutations = {}
    for name, config in mutation_variants().items():
        layer = enumerate_profiles(4, 4, **config)[1]
        mutations[name] = {"nonempty": bool(layer), "uniform": len(set(layer.values())) <= 1}
    return {"structural": structural_audit(), "cases": cases,
            "mutations": mutations}


if __name__ == "__main__":
    out = run()
    print(json.dumps(out, indent=2, sort_keys=True))
    Path(__file__).with_name("results.json").write_text(
        json.dumps(out, indent=2, sort_keys=True) + "\n", encoding="utf-8")
