"""Contract examples and invalid-input tests for records_sort."""
from copy import deepcopy
import unittest
from math import inf, nan
from exercises.records_sort import sort_records

CASES = [(([{'score': 2, 'id': 'a'}, {'score': 1}, {'score': 2, 'id': 'b'}], 'score'), [{'score': 1}, {'score': 2, 'id': 'a'}, {'score': 2, 'id': 'b'}]), (([{'x': 1}, {'x': 2}], 'x', True), [{'x': 2}, {'x': 1}]), (([], 'x'), [])]
INVALID = [([{}], 'x'), ([{'x': 1}, {'x': 'a'}], 'x'), (None, 'x'), ([], 'x', 1)]

class ContractTests(unittest.TestCase):
    def test_examples_and_no_input_mutation(self):
        for arguments, expected in CASES:
            with self.subTest(arguments=arguments):
                before = deepcopy(arguments)
                self.assertEqual(sort_records(*arguments), expected)
                self.assertEqual(arguments, before)

    def test_invalid_inputs_fail_explicitly(self):
        for arguments in INVALID:
            with self.subTest(arguments=arguments), self.assertRaises(ValueError):
                sort_records(*arguments)

if __name__ == "__main__":
    unittest.main()
