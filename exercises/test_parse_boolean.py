"""Contract examples and invalid-input tests for parse_boolean."""
from copy import deepcopy
import unittest
from exercises.parse_boolean import parse_boolean

CASES = [(('TRUE',), True), ((' no ',), False), (('1',), True), (('off',), False), (('yes',), True)]
INVALID = [('',), ('maybe',), (True,), (None,), ('2',)]

class ContractTests(unittest.TestCase):
    def test_examples_and_no_input_mutation(self):
        for arguments, expected in CASES:
            with self.subTest(arguments=arguments):
                before = deepcopy(arguments)
                self.assertEqual(parse_boolean(*arguments), expected)
                self.assertEqual(arguments, before)

    def test_invalid_inputs_fail_explicitly(self):
        for arguments in INVALID:
            with self.subTest(arguments=arguments), self.assertRaises(ValueError):
                parse_boolean(*arguments)

if __name__ == "__main__":
    unittest.main()
