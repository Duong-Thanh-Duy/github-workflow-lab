"""Contract examples and invalid-input tests for text_excerpt."""
from copy import deepcopy
import unittest
from exercises.text_excerpt import text_excerpt

CASES = [(('  hello \n world  ', 20), 'hello world'), (('hello world', 6), 'hello…'), (('abc', 1), '…'), (('', 3), ''), (('abc', 3), 'abc')]
INVALID = [(None, 3), ('x', 0), ('x', True)]

class ContractTests(unittest.TestCase):
    def test_examples_and_no_input_mutation(self):
        for arguments, expected in CASES:
            with self.subTest(arguments=arguments):
                before = deepcopy(arguments)
                self.assertEqual(text_excerpt(*arguments), expected)
                self.assertEqual(arguments, before)

    def test_invalid_inputs_fail_explicitly(self):
        for arguments in INVALID:
            with self.subTest(arguments=arguments), self.assertRaises(ValueError):
                text_excerpt(*arguments)

if __name__ == "__main__":
    unittest.main()
