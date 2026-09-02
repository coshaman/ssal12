import unittest
from collections import Counter

from near_balanced_profiles.verify import (
    build_permutation,
    enumerate_profiles,
    mutation_variants,
)


class SignedGridVerifierTests(unittest.TestCase):
    def test_orders_are_permutation_and_defect_profiles_are_uniform_at_m5_k5(self):
        points, permutation = build_permutation(5)
        self.assertEqual(len(points), 50)
        self.assertEqual(sorted(permutation), list(range(1, 51)))
        profiles = enumerate_profiles(5, 5)
        self.assertEqual(len(profiles[0]), 120)
        self.assertEqual(len(profiles[1]), 120)
        self.assertEqual(set(profiles[0].values()), {32})
        self.assertEqual(set(profiles[1].values()), {640})

    def test_mutations_break_defect_one_uniformity(self):
        normal = enumerate_profiles(4, 4)[1]
        self.assertTrue(normal)
        self.assertEqual(len(set(normal.values())), 1)
        for name, config in mutation_variants().items():
            with self.subTest(name=name):
                profiles = enumerate_profiles(4, 4, **config)
                values = list(profiles[1].values())
                self.assertTrue(not values or len(set(values)) != 1)

    def test_total_profile_discrepancy_is_bounded_by_bad_subsets(self):
        profiles = enumerate_profiles(3, 4)
        all_counts = Counter()
        for layer in profiles.values():
            all_counts.update(layer)
        expected = 1
        import math
        expected = math.comb(18, 4) / math.factorial(4)
        self.assertLessEqual(max(abs(v - expected) for v in all_counts.values()),
                             sum(profiles[2].values()))

    def test_feasible_small_layers_are_uniform(self):
        for m, k in ((2, 2), (2, 3), (2, 4), (3, 2), (3, 3)):
            with self.subTest(m=m, k=k):
                profiles = enumerate_profiles(m, k)
                for defect in (0, 1):
                    values = list(profiles[defect].values())
                    if values:
                        self.assertEqual(len(set(values)), 1)


if __name__ == "__main__":
    unittest.main()
