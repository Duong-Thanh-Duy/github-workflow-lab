"""Contract examples and invalid-input tests for sliding_maximum."""
from copy import deepcopy
import unittest
from exercises.sliding_maximum import sliding_maximum

CASES = [(([1, 3, -1, -3, 5, 3, 6, 7], 3), [3, 3, 5, 5, 6, 7]), (([2, 2, 1], 2), [2, 2]), (([], 2), []), (([1], 2), [])]
INVALID = [([1], 0), ([1], True), ([True], 1)]

class ContractTests(unittest.TestCase):
    def test_examples_and_no_input_mutation(self):
        for arguments, expected in CASES:
            with self.subTest(arguments=arguments):
                before = deepcopy(arguments)
                self.assertEqual(sliding_maximum(*arguments), expected)
                self.assertEqual(arguments, before)

    def test_invalid_inputs_fail_explicitly(self):
        for arguments in INVALID:
            with self.subTest(arguments=arguments), self.assertRaises(ValueError):
                sliding_maximum(*arguments)

if __name__ == "__main__":
    unittest.main()
