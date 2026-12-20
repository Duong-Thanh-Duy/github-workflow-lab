"""Contract examples and invalid-input tests for majority_value."""
from copy import deepcopy
import unittest
from exercises.majority_value import majority_value

CASES = [(([2, 2, 1, 2],), 2), (([1, 2],), None), (([],), None), (([0, 0, 1],), 0)]
INVALID = [([1, True],), ([1.5],), (None,)]

class ContractTests(unittest.TestCase):
    def test_examples_and_no_input_mutation(self):
        for arguments, expected in CASES:
            with self.subTest(arguments=arguments):
                before = deepcopy(arguments)
                self.assertEqual(majority_value(*arguments), expected)
                self.assertEqual(arguments, before)

    def test_invalid_inputs_fail_explicitly(self):
        for arguments in INVALID:
            with self.subTest(arguments=arguments), self.assertRaises(ValueError):
                majority_value(*arguments)

if __name__ == "__main__":
    unittest.main()
