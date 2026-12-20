"""Contract examples and invalid-input tests for records_project."""
from copy import deepcopy
import unittest
from math import inf, nan
from exercises.records_project import project_records

CASES = [(([{'id': 1, 'name': 'Duy', 'extra': 2}], ['name', 'id']), [{'name': 'Duy', 'id': 1}]), (([{}], []), [{}]), (([], ['id']), [])]
INVALID = [([{}], ['id']), ([], ['id', 'id']), (None, []), ([], [None]), ([], 'id')]

class ContractTests(unittest.TestCase):
    def test_examples_and_no_input_mutation(self):
        for arguments, expected in CASES:
            with self.subTest(arguments=arguments):
                before = deepcopy(arguments)
                self.assertEqual(project_records(*arguments), expected)
                self.assertEqual(arguments, before)

    def test_invalid_inputs_fail_explicitly(self):
        for arguments in INVALID:
            with self.subTest(arguments=arguments), self.assertRaises(ValueError):
                project_records(*arguments)

if __name__ == "__main__":
    unittest.main()
