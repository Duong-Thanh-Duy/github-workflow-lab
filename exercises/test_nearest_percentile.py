"""Contract examples and invalid-input tests for nearest_percentile."""
from copy import deepcopy
import unittest
from math import inf, nan
from exercises.nearest_percentile import nearest_percentile

CASES = [(([4, 1, 3, 2], 50), 2), (([4, 1, 3, 2], 0), 1), (([4, 1, 3, 2], 100), 4), (([7], 75), 7)]
INVALID = [([], 50), ([1], -1), ([1], 101), ([1], True), ([nan], 50), (None, 50)]

class ContractTests(unittest.TestCase):
    def test_examples_and_no_input_mutation(self):
        for arguments, expected in CASES:
            with self.subTest(arguments=arguments):
                before = deepcopy(arguments)
                self.assertEqual(nearest_percentile(*arguments), expected)
                self.assertEqual(arguments, before)

    def test_invalid_inputs_fail_explicitly(self):
        for arguments in INVALID:
            with self.subTest(arguments=arguments), self.assertRaises(ValueError):
                nearest_percentile(*arguments)

if __name__ == "__main__":
    unittest.main()
