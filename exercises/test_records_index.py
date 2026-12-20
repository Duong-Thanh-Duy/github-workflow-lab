"""Contract examples and invalid-input tests for records_index."""
from copy import deepcopy
import unittest
from math import inf, nan
from exercises.records_index import index_records

CASES = [(([{'id': 2}, {'id': 1}], 'id'), {2: {'id': 2}, 1: {'id': 1}}), (([], 'id'), {}), (([{'id': None}], 'id'), {None: {'id': None}})]
INVALID = [([{'id': 1}, {'id': 1}], 'id'), ([{}], 'id'), ([{'id': []}], 'id'), (None, 'id')]

class ContractTests(unittest.TestCase):
    def test_examples_and_no_input_mutation(self):
        for arguments, expected in CASES:
            with self.subTest(arguments=arguments):
                before = deepcopy(arguments)
                self.assertEqual(index_records(*arguments), expected)
                self.assertEqual(arguments, before)

    def test_invalid_inputs_fail_explicitly(self):
        for arguments in INVALID:
            with self.subTest(arguments=arguments), self.assertRaises(ValueError):
                index_records(*arguments)

if __name__ == "__main__":
    unittest.main()
