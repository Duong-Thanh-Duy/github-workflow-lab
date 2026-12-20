"""Contract examples and invalid-input tests for line_endings."""
from copy import deepcopy
import unittest
from exercises.line_endings import normalize_line_endings

CASES = [(('a\r\nb\rc\n',), 'a\nb\nc\n'), (('a\nb\n', '\r\n'), 'a\r\nb\r\n'), (('',), ''), (('a\n\n',), 'a\n\n')]
INVALID = [(None,), ('x', '\r'), ('x', None)]

class ContractTests(unittest.TestCase):
    def test_examples_and_no_input_mutation(self):
        for arguments, expected in CASES:
            with self.subTest(arguments=arguments):
                before = deepcopy(arguments)
                self.assertEqual(normalize_line_endings(*arguments), expected)
                self.assertEqual(arguments, before)

    def test_invalid_inputs_fail_explicitly(self):
        for arguments in INVALID:
            with self.subTest(arguments=arguments), self.assertRaises(ValueError):
                normalize_line_endings(*arguments)

if __name__ == "__main__":
    unittest.main()
