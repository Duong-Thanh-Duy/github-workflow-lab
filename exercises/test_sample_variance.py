"""Contract examples and invalid-input tests for sample_variance."""
from copy import deepcopy
import unittest
from math import inf, nan
from exercises.sample_variance import sample_variance

CASES = [(([1, 2, 3],), 1.0), (([2, 4],), 2.0), (([5, 5, 5],), 0.0)]
INVALID = [([],), ([1],), ([1, nan],), ([True, 2],), (None,)]

class ContractTests(unittest.TestCase):
    def test_examples_and_no_input_mutation(self):
        for arguments, expected in CASES:
            with self.subTest(arguments=arguments):
                before = deepcopy(arguments)
                self.assertEqual(sample_variance(*arguments), expected)
                self.assertEqual(arguments, before)

    def test_invalid_inputs_fail_explicitly(self):
        for arguments in INVALID:
            with self.subTest(arguments=arguments), self.assertRaises(ValueError):
                sample_variance(*arguments)

if __name__ == "__main__":
    unittest.main()
