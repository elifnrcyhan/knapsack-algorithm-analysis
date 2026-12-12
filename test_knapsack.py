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
            expected = brute_force(items, capacity)
            for result in (backtracking(items, capacity), memoization(items, capacity), tabulation(items, capacity)):
                self.assertEqual(result.value, expected.value)
                self.assert_solution_is_consistent(items, capacity, result)

    def assert_solution_is_consistent(self, items, capacity, result):
        self.assertLessEqual(result.weight, capacity)
        self.assertEqual(result.weight, sum(items[i].weight for i in result.indices))
        self.assertEqual(result.value, sum(items[i].value for i in result.indices))

    def test_memoization_handles_large_n_without_recursion_error(self):
        items = [Item(str(i), 1, 1) for i in range(1000)]
        result = memoization(items, 1000)
        self.assertEqual(result.value, 1000)
        self.assert_solution_is_consistent(items, 1000, result)


if __name__ == "__main__":
    unittest.main()
