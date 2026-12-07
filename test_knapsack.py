import random
import unittest

from knapsack import Item, backtracking, brute_force, greedy, memoization, tabulation


class KnapsackTests(unittest.TestCase):
    def test_counterexample_to_greedy(self):
        items = [Item("A", 10, 60), Item("B", 20, 100), Item("C", 30, 120)]
        self.assertEqual(greedy(items, 50).value, 160)
        self.assertEqual(tabulation(items, 50).value, 220)

    def test_100_random_instances_against_brute_force(self):
        rng = random.Random(20261207)
        for _ in range(100):
            items = [Item(str(i), rng.randint(1, 20), rng.randint(1, 100)) for i in range(rng.randint(1, 20))]
            capacity = rng.randint(1, 80)
            expected = brute_force(items, capacity).value
            self.assertEqual(backtracking(items, capacity).value, expected)
            self.assertEqual(memoization(items, capacity).value, expected)
            self.assertEqual(tabulation(items, capacity).value, expected)


if __name__ == "__main__":
    unittest.main()
