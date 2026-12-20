"""Contract examples and invalid-input tests for records_rename."""
from copy import deepcopy
import unittest
from math import inf, nan
from exercises.records_rename import rename_record_fields

CASES = [(([{'first': 'Duy', 'id': 1}], {'first': 'name'}), [{'name': 'Duy', 'id': 1}]), (([{'id': 1}], {'missing': 'other'}), [{'id': 1}]), (([], {}), [])]
INVALID = [([{'a': 1, 'b': 2}], {'a': 'b'}), ([], {'a': ''}), (None, {}), ([], None)]

class ContractTests(unittest.TestCase):
    def test_examples_and_no_input_mutation(self):
        for arguments, expected in CASES:
            with self.subTest(arguments=arguments):
                before = deepcopy(arguments)
                self.assertEqual(rename_record_fields(*arguments), expected)
                self.assertEqual(arguments, before)

    def test_invalid_inputs_fail_explicitly(self):
        for arguments in INVALID:
            with self.subTest(arguments=arguments), self.assertRaises(ValueError):
                rename_record_fields(*arguments)

if __name__ == "__main__":
    unittest.main()
