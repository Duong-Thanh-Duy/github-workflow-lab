"""Contract examples and invalid-input tests for deep_merge."""
from copy import deepcopy
import unittest
from math import inf, nan
from exercises.deep_merge import deep_merge

CASES = [(({'app': {'a': 1, 'list': [1]}, 'keep': True}, {'app': {'b': 2, 'list': [2]}}), {'app': {'a': 1, 'b': 2, 'list': [2]}, 'keep': True}), (({'a': 1}, {'a': None}), {'a': None}), (({}, {}), {})]
INVALID = [(None, {}), ({1: 2}, {}), ({'a': (1, 2)}, {}), ({'a': inf}, {})]

class ContractTests(unittest.TestCase):
    def test_examples_and_no_input_mutation(self):
        for arguments, expected in CASES:
            with self.subTest(arguments=arguments):
                before = deepcopy(arguments)
                self.assertEqual(deep_merge(*arguments), expected)
                self.assertEqual(arguments, before)

    def test_invalid_inputs_fail_explicitly(self):
        for arguments in INVALID:
            with self.subTest(arguments=arguments), self.assertRaises(ValueError):
                deep_merge(*arguments)

if __name__ == "__main__":
    unittest.main()
