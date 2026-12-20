"""Contract examples and invalid-input tests for records_group."""
from copy import deepcopy
import unittest
from math import inf, nan
from exercises.records_group import group_records

CASES = [(([{'team': 'a', 'id': 1}, {'team': 'b', 'id': 2}, {'team': 'a', 'id': 3}], 'team'), {'a': [{'team': 'a', 'id': 1}, {'team': 'a', 'id': 3}], 'b': [{'team': 'b', 'id': 2}]}), (([], 'id'), {}), (([{'id': None}], 'id'), {None: [{'id': None}]})]
INVALID = [(None, 'id'), ([{}], 'id'), ([{'id': []}], 'id'), ([], '')]

class ContractTests(unittest.TestCase):
    def test_examples_and_no_input_mutation(self):
        for arguments, expected in CASES:
            with self.subTest(arguments=arguments):
                before = deepcopy(arguments)
                self.assertEqual(group_records(*arguments), expected)
                self.assertEqual(arguments, before)

    def test_invalid_inputs_fail_explicitly(self):
        for arguments in INVALID:
            with self.subTest(arguments=arguments), self.assertRaises(ValueError):
                group_records(*arguments)

if __name__ == "__main__":
    unittest.main()
