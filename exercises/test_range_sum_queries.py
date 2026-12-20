"""Contract examples and invalid-input tests for range_sum_queries."""
from copy import deepcopy
import unittest
from exercises.range_sum_queries import range_sums

CASES = [(([2, -1, 4], [(0, 3), (1, 3), (2, 2)]), [5, 3, 0]), (([], [(0, 0)]), [0]), (([1], []), [])]
INVALID = [([1], [(0, 2)]), ([1], [(1, 0)]), ([1], [(-1, 0)]), ([1], [(True, 1)])]

class ContractTests(unittest.TestCase):
    def test_examples_and_no_input_mutation(self):
        for arguments, expected in CASES:
            with self.subTest(arguments=arguments):
                before = deepcopy(arguments)
                self.assertEqual(range_sums(*arguments), expected)
                self.assertEqual(arguments, before)

    def test_invalid_inputs_fail_explicitly(self):
        for arguments in INVALID:
            with self.subTest(arguments=arguments), self.assertRaises(ValueError):
                range_sums(*arguments)

if __name__ == "__main__":
    unittest.main()
