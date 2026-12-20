from itertools import product
import unittest

from exercises.max_subarray import max_subarray


class SubarrayTests(unittest.TestCase):
    def test_known_mixed_and_all_negative_examples(self):
        self.assertEqual(max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]), (3, 7, 6))
        self.assertEqual(max_subarray([-5, -2, -3]), (1, 2, -2))
        self.assertEqual(max_subarray([7]), (0, 1, 7))

    def test_ties_keep_first_discovered_interval(self):
        self.assertEqual(max_subarray([0, 1, -1, 1]), (0, 2, 1))
        self.assertEqual(max_subarray([0, 0]), (0, 1, 0))

    def test_exhaustive_small_inputs_against_all_intervals(self):
        for values in product([-1, 0, 1], repeat=5):
            start, end, total = max_subarray(values)
            expected = max(sum(values[left:right]) for left in range(5) for right in range(left + 1, 6))
            self.assertEqual(total, expected)
            self.assertEqual(sum(values[start:end]), expected)

    def test_invalid_input(self):
        for values in [[], [True], [1.5], ["2"]]:
            with self.subTest(values=values), self.assertRaises(ValueError):
                max_subarray(values)


if __name__ == "__main__":
    unittest.main()
