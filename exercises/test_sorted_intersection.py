"""Contract examples and invalid-input tests for sorted_intersection."""
from copy import deepcopy
import unittest
from exercises.sorted_intersection import sorted_intersection

CASES = [(([1, 2, 2, 4], [2, 2, 3]), [2]), (([], [1]), []), (([-2, 0], [-2, 0, 1]), [-2, 0])]
INVALID = [([2, 1], []), ([True], []), ([], None)]

class ContractTests(unittest.TestCase):
    def test_examples_and_no_input_mutation(self):
        for arguments, expected in CASES:
            with self.subTest(arguments=arguments):
                before = deepcopy(arguments)
                self.assertEqual(sorted_intersection(*arguments), expected)
                self.assertEqual(arguments, before)

    def test_invalid_inputs_fail_explicitly(self):
        for arguments in INVALID:
            with self.subTest(arguments=arguments), self.assertRaises(ValueError):
                sorted_intersection(*arguments)

if __name__ == "__main__":
    unittest.main()
