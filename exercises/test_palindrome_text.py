"""Contract examples and invalid-input tests for palindrome_text."""
from copy import deepcopy
import unittest
from exercises.palindrome_text import palindrome_text

CASES = [(('A man, a plan, a canal: Panama!',), True), (('abc',), False), (('---',), True), (('Đađ',), True), (('12 21',), True)]
INVALID = [(None,), (123,), ([],)]

class ContractTests(unittest.TestCase):
    def test_examples_and_no_input_mutation(self):
        for arguments, expected in CASES:
            with self.subTest(arguments=arguments):
                before = deepcopy(arguments)
                self.assertEqual(palindrome_text(*arguments), expected)
                self.assertEqual(arguments, before)

    def test_invalid_inputs_fail_explicitly(self):
        for arguments in INVALID:
            with self.subTest(arguments=arguments), self.assertRaises(ValueError):
                palindrome_text(*arguments)

if __name__ == "__main__":
    unittest.main()
