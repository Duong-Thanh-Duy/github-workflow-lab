"""Contract examples and invalid-input tests for sorted_union."""
from copy import deepcopy
import unittest
from exercises.sorted_union import sorted_union

CASES = [(([1, 2, 2, 4], [2, 3]), [1, 2, 3, 4]), (([], []), []), (([], [-1, -1]), [-1])]
INVALID = [([2, 1], []), ([True], []), ([], None)]

class ContractTests(unittest.TestCase):
    def test_examples_and_no_input_mutation(self):
        for arguments, expected in CASES:
            with self.subTest(arguments=arguments):
                before = deepcopy(arguments)
                self.assertEqual(sorted_union(*arguments), expected)
                self.assertEqual(arguments, before)

    def test_invalid_inputs_fail_explicitly(self):
        for arguments in INVALID:
            with self.subTest(arguments=arguments), self.assertRaises(ValueError):
                sorted_union(*arguments)

if __name__ == "__main__":
    unittest.main()
