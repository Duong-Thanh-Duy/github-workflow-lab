"""Contract examples and invalid-input tests for linear_interpolation."""
from copy import deepcopy
import unittest
from math import inf, nan
from exercises.linear_interpolation import interpolate

CASES = [(([0, 10], [0, 100], 2.5), 25.0), (([0, 2, 4], [0, 8, 10], 2), 8.0), (([0, 10], [5, 15], 10), 15), (([0, 10], [5, 15], -1, True), 5)]
INVALID = [([0, 0], [1, 2], 0), ([0], [1], 0), ([0, 1], [0], 0), ([0, 1], [0, 1], 2), ([0, 1], [0, 1], inf)]

class ContractTests(unittest.TestCase):
    def test_examples_and_no_input_mutation(self):
        for arguments, expected in CASES:
            with self.subTest(arguments=arguments):
                before = deepcopy(arguments)
                self.assertEqual(interpolate(*arguments), expected)
                self.assertEqual(arguments, before)

    def test_invalid_inputs_fail_explicitly(self):
        for arguments in INVALID:
            with self.subTest(arguments=arguments), self.assertRaises(ValueError):
                interpolate(*arguments)

if __name__ == "__main__":
    unittest.main()
