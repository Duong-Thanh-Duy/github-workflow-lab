"""Contract examples and invalid-input tests for two_sum."""
from copy import deepcopy
import unittest
from exercises.two_sum import two_sum

CASES = [(([2, 7, 11, 15], 9), (0, 1)), (([3, 3], 6), (0, 1)), (([-2, 4, 6], 4), (0, 2)), (([], 1), None), (([1, 2], 9), None)]
INVALID = [([True], 1), ([1], True), (None, 1)]

class ContractTests(unittest.TestCase):
    def test_examples_and_no_input_mutation(self):
        for arguments, expected in CASES:
            with self.subTest(arguments=arguments):
                before = deepcopy(arguments)
                self.assertEqual(two_sum(*arguments), expected)
                self.assertEqual(arguments, before)

    def test_invalid_inputs_fail_explicitly(self):
        for arguments in INVALID:
            with self.subTest(arguments=arguments), self.assertRaises(ValueError):
                two_sum(*arguments)

if __name__ == "__main__":
    unittest.main()
