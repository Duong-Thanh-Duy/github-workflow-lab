"""Contract examples and invalid-input tests for weighted_mean."""
from copy import deepcopy
import unittest
from math import inf, nan
from exercises.weighted_mean import weighted_mean

CASES = [(([10, 20], [1, 3]), 17.5), (([3, 99], [2, 0]), 3.0), (([-2, 2], [1, 1]), 0.0)]
INVALID = [([], []), ([1], [0]), ([1], [-1]), ([1, 2], [1]), ([inf], [1]), ([True], [1])]

class ContractTests(unittest.TestCase):
    def test_examples_and_no_input_mutation(self):
        for arguments, expected in CASES:
            with self.subTest(arguments=arguments):
                before = deepcopy(arguments)
                self.assertEqual(weighted_mean(*arguments), expected)
                self.assertEqual(arguments, before)

    def test_invalid_inputs_fail_explicitly(self):
        for arguments in INVALID:
            with self.subTest(arguments=arguments), self.assertRaises(ValueError):
                weighted_mean(*arguments)

if __name__ == "__main__":
    unittest.main()
