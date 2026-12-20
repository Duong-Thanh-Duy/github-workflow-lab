"""Contract examples and invalid-input tests for bounded_integer."""
from copy import deepcopy
import unittest
from exercises.bounded_integer import parse_integer

CASES = [(('+001',), 1), (('-12', -12, 20), -12), (('0', 0, 0), 0)]
INVALID = [('1.0',), (' 1',), ('١',), ('1\n',), ('11', 0, 10), ('1', 2, 1), (None,), ('1', True, 4)]

class ContractTests(unittest.TestCase):
    def test_examples_and_no_input_mutation(self):
        for arguments, expected in CASES:
            with self.subTest(arguments=arguments):
                before = deepcopy(arguments)
                self.assertEqual(parse_integer(*arguments), expected)
                self.assertEqual(arguments, before)

    def test_invalid_inputs_fail_explicitly(self):
        for arguments in INVALID:
            with self.subTest(arguments=arguments), self.assertRaises(ValueError):
                parse_integer(*arguments)

if __name__ == "__main__":
    unittest.main()
