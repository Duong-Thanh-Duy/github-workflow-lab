"""Contract examples and invalid-input tests for indent_block."""
from copy import deepcopy
import unittest
from exercises.indent_block import indent_block

CASES = [(('a\nb', 2), '  a\n  b'), (('a\r\n\r\n', 1), ' a\r\n \r\n'), (('',), ''), (('x\n', 0), 'x\n')]
INVALID = [(None,), ('x', -1), ('x', True), ('x', 257)]

class ContractTests(unittest.TestCase):
    def test_examples_and_no_input_mutation(self):
        for arguments, expected in CASES:
            with self.subTest(arguments=arguments):
                before = deepcopy(arguments)
                self.assertEqual(indent_block(*arguments), expected)
                self.assertEqual(arguments, before)

    def test_invalid_inputs_fail_explicitly(self):
        for arguments in INVALID:
            with self.subTest(arguments=arguments), self.assertRaises(ValueError):
                indent_block(*arguments)

if __name__ == "__main__":
    unittest.main()
