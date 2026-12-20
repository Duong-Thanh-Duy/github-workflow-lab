"""Contract examples and invalid-input tests for integer_histogram."""
from copy import deepcopy
import unittest
from math import inf, nan
from exercises.integer_histogram import integer_histogram

CASES = [(([0, 1, 2, 3, 4], [0, 2, 4]), [2, 3]), (([], [0, 10]), [0]), (([-3, -1, 0], [-3, -1, 0]), [1, 2])]
INVALID = [([5], [0, 4]), ([], [0]), ([], [0, 0]), ([True], [0, 1]), (None, [0, 1])]

class ContractTests(unittest.TestCase):
    def test_examples_and_no_input_mutation(self):
        for arguments, expected in CASES:
            with self.subTest(arguments=arguments):
                before = deepcopy(arguments)
                self.assertEqual(integer_histogram(*arguments), expected)
                self.assertEqual(arguments, before)

    def test_invalid_inputs_fail_explicitly(self):
        for arguments in INVALID:
            with self.subTest(arguments=arguments), self.assertRaises(ValueError):
                integer_histogram(*arguments)

if __name__ == "__main__":
    unittest.main()
