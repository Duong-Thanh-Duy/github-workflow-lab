"""Contract examples and invalid-input tests for line_numbers."""
from copy import deepcopy
import unittest
from exercises.line_numbers import number_lines

CASES = [(('a\nb\n',), '1: a\n2: b'), (('a\nb', 9), ' 9: a\n10: b'), (('',), ''), (('\n', 0), '0: ')]
INVALID = [(None,), ('a', -1), ('a', True)]

class ContractTests(unittest.TestCase):
    def test_examples_and_no_input_mutation(self):
        for arguments, expected in CASES:
            with self.subTest(arguments=arguments):
                before = deepcopy(arguments)
                self.assertEqual(number_lines(*arguments), expected)
                self.assertEqual(arguments, before)

    def test_invalid_inputs_fail_explicitly(self):
        for arguments in INVALID:
            with self.subTest(arguments=arguments), self.assertRaises(ValueError):
                number_lines(*arguments)

if __name__ == "__main__":
    unittest.main()
