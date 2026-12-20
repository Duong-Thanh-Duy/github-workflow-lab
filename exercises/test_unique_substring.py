"""Contract examples and invalid-input tests for unique_substring."""
from copy import deepcopy
import unittest
from exercises.unique_substring import unique_substring

CASES = [(('abcabcbb',), 'abc'), (('bbbbb',), 'b'), (('pwwkew',), 'wke'), (('',), ''), (('đ🚀đa',), '🚀đa')]
INVALID = [(None,), (123,), ([],)]

class ContractTests(unittest.TestCase):
    def test_examples_and_no_input_mutation(self):
        for arguments, expected in CASES:
            with self.subTest(arguments=arguments):
                before = deepcopy(arguments)
                self.assertEqual(unique_substring(*arguments), expected)
                self.assertEqual(arguments, before)

    def test_invalid_inputs_fail_explicitly(self):
        for arguments in INVALID:
            with self.subTest(arguments=arguments), self.assertRaises(ValueError):
                unique_substring(*arguments)

if __name__ == "__main__":
    unittest.main()
