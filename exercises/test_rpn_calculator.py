"""Contract examples and invalid-input tests for rpn_calculator."""
from copy import deepcopy
import unittest
from math import inf, nan
from exercises.rpn_calculator import evaluate_rpn

CASES = [((['2', '3', '+', '4', '*'],), 20), ((['7', '-2', '//'],), -4), ((['-3'],), -3), ((['4', '2', '-'],), 2)]
INVALID = [([],), (['1', '2'],), (['+'],), (['1', '0', '//'],), (["__import__('os')"],), (None,)]

class ContractTests(unittest.TestCase):
    def test_examples_and_no_input_mutation(self):
        for arguments, expected in CASES:
            with self.subTest(arguments=arguments):
                before = deepcopy(arguments)
                self.assertEqual(evaluate_rpn(*arguments), expected)
                self.assertEqual(arguments, before)

    def test_invalid_inputs_fail_explicitly(self):
        for arguments in INVALID:
            with self.subTest(arguments=arguments), self.assertRaises(ValueError):
                evaluate_rpn(*arguments)

if __name__ == "__main__":
    unittest.main()
