"""Contract examples and invalid-input tests for expression_tokens."""
from copy import deepcopy
import unittest
from math import inf, nan
from exercises.expression_tokens import expression_tokens

CASES = [(('12 + 3*(4-1)',), ['12', '+', '3', '*', '(', '4', '-', '1', ')']), ((' -2 / 1\n',), ['-', '2', '/', '1']), (('',), []), (('1++2',), ['1', '+', '+', '2'])]
INVALID = [(None,), ('a+1',), ('١+1',), ('1.2',), ('99999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999999',)]

class ContractTests(unittest.TestCase):
    def test_examples_and_no_input_mutation(self):
        for arguments, expected in CASES:
            with self.subTest(arguments=arguments):
                before = deepcopy(arguments)
                self.assertEqual(expression_tokens(*arguments), expected)
                self.assertEqual(arguments, before)

    def test_invalid_inputs_fail_explicitly(self):
        for arguments in INVALID:
            with self.subTest(arguments=arguments), self.assertRaises(ValueError):
                expression_tokens(*arguments)

if __name__ == "__main__":
    unittest.main()
