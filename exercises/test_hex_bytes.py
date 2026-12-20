"""Contract examples and invalid-input tests for hex_bytes."""
from copy import deepcopy
import unittest
from exercises.hex_bytes import parse_hex_bytes

CASES = [(('00ffA1',), b'\x00\xff\xa1'), (('',), b''), (('4869',), b'Hi')]
INVALID = [(None,), ('0',), ('gg',), ('0xff',), ('aa bb',), ('aa\n',)]

class ContractTests(unittest.TestCase):
    def test_examples_and_no_input_mutation(self):
        for arguments, expected in CASES:
            with self.subTest(arguments=arguments):
                before = deepcopy(arguments)
                self.assertEqual(parse_hex_bytes(*arguments), expected)
                self.assertEqual(arguments, before)

    def test_invalid_inputs_fail_explicitly(self):
        for arguments in INVALID:
            with self.subTest(arguments=arguments), self.assertRaises(ValueError):
                parse_hex_bytes(*arguments)

if __name__ == "__main__":
    unittest.main()
