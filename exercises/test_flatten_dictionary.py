"""Contract examples and invalid-input tests for flatten_dictionary."""
from copy import deepcopy
import unittest
from math import inf, nan
from exercises.flatten_dictionary import flatten_dictionary

CASES = [(({'a': {'b': 1}, 'a.b': 2, 'empty': {}, 'list': [1]},), {('a', 'b'): 1, ('a.b',): 2, ('empty',): {}, ('list',): [1]}), (({},), {})]
INVALID = [(None,), ({1: 'x'},), ({'a': {1: 'x'}},)]

class ContractTests(unittest.TestCase):
    def test_examples_and_no_input_mutation(self):
        for arguments, expected in CASES:
            with self.subTest(arguments=arguments):
                before = deepcopy(arguments)
                self.assertEqual(flatten_dictionary(*arguments), expected)
                self.assertEqual(arguments, before)

    def test_invalid_inputs_fail_explicitly(self):
        for arguments in INVALID:
            with self.subTest(arguments=arguments), self.assertRaises(ValueError):
                flatten_dictionary(*arguments)

if __name__ == "__main__":
    unittest.main()
