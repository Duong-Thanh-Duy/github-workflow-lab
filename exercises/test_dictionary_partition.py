"""Contract examples and invalid-input tests for dictionary_partition."""
from copy import deepcopy
import unittest
from math import inf, nan
from exercises.dictionary_partition import partition_dictionary

CASES = [(({'a': 1, 'b': 2, 'c': 3}, ['b', 'missing']), ({'b': 2}, {'a': 1, 'c': 3})), (({}, []), ({}, {})), (({'x': None}, ['x', 'x']), ({'x': None}, {}))]
INVALID = [(None, []), ({}, None), ({}, [1]), ({1: 'x'}, [])]

class ContractTests(unittest.TestCase):
    def test_examples_and_no_input_mutation(self):
        for arguments, expected in CASES:
            with self.subTest(arguments=arguments):
                before = deepcopy(arguments)
                self.assertEqual(partition_dictionary(*arguments), expected)
                self.assertEqual(arguments, before)

    def test_invalid_inputs_fail_explicitly(self):
        for arguments in INVALID:
            with self.subTest(arguments=arguments), self.assertRaises(ValueError):
                partition_dictionary(*arguments)

if __name__ == "__main__":
    unittest.main()
