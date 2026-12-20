"""Contract examples and invalid-input tests for records_diff."""
from copy import deepcopy
import unittest
from math import inf, nan
from exercises.records_diff import diff_records

CASES = [(([{'id': 1, 'v': 'a'}, {'id': 2}], [{'id': 1, 'v': 'b'}, {'id': 3}], 'id'), {'added': [{'id': 3}], 'removed': [{'id': 2}], 'changed': [({'id': 1, 'v': 'a'}, {'id': 1, 'v': 'b'})]}), (([], [], 'id'), {'added': [], 'removed': [], 'changed': []}), (([{'id': 1}], [{'id': 1}], 'id'), {'added': [], 'removed': [], 'changed': []})]
INVALID = [(None, [], 'id'), ([], [{'id': 1}, {'id': 1}], 'id'), ([{}], [], 'id')]

class ContractTests(unittest.TestCase):
    def test_examples_and_no_input_mutation(self):
        for arguments, expected in CASES:
            with self.subTest(arguments=arguments):
                before = deepcopy(arguments)
                self.assertEqual(diff_records(*arguments), expected)
                self.assertEqual(arguments, before)

    def test_invalid_inputs_fail_explicitly(self):
        for arguments in INVALID:
            with self.subTest(arguments=arguments), self.assertRaises(ValueError):
                diff_records(*arguments)

if __name__ == "__main__":
    unittest.main()
