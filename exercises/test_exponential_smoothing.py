"""Contract examples and invalid-input tests for exponential_smoothing."""
from copy import deepcopy
import unittest
from math import inf, nan
from exercises.exponential_smoothing import exponential_smoothing

CASES = [(([10, 20, 30], 0.5), [10, 15, 22.5]), (([10, 20], 0), [10, 10]), (([10, 20], 1), [10, 20]), (([], 0.5), [])]
INVALID = [([1], -0.1), ([1], 1.1), ([1], True), ([nan], 0.5), (None, 0.5)]

class ContractTests(unittest.TestCase):
    def test_examples_and_no_input_mutation(self):
        for arguments, expected in CASES:
            with self.subTest(arguments=arguments):
                before = deepcopy(arguments)
                self.assertEqual(exponential_smoothing(*arguments), expected)
                self.assertEqual(arguments, before)

    def test_invalid_inputs_fail_explicitly(self):
        for arguments in INVALID:
            with self.subTest(arguments=arguments), self.assertRaises(ValueError):
                exponential_smoothing(*arguments)

if __name__ == "__main__":
    unittest.main()
