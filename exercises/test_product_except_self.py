"""Contract examples and invalid-input tests for product_except_self."""
from copy import deepcopy
import unittest
from exercises.product_except_self import product_except_self

CASES = [(([1, 2, 3, 4],), [24, 12, 8, 6]), (([0, 2, 3],), [6, 0, 0]), (([0, 0],), [0, 0]), (([-1, 2, -3],), [-6, 3, -2]), (([7],), [1]), (([],), [])]
INVALID = [([1, True],), ([1.5],), (None,)]

class ContractTests(unittest.TestCase):
    def test_examples_and_no_input_mutation(self):
        for arguments, expected in CASES:
            with self.subTest(arguments=arguments):
                before = deepcopy(arguments)
                self.assertEqual(product_except_self(*arguments), expected)
                self.assertEqual(arguments, before)

    def test_invalid_inputs_fail_explicitly(self):
        for arguments in INVALID:
            with self.subTest(arguments=arguments), self.assertRaises(ValueError):
                product_except_self(*arguments)

if __name__ == "__main__":
    unittest.main()
