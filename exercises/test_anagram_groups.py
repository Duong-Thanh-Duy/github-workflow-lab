"""Contract examples and invalid-input tests for anagram_groups."""
from copy import deepcopy
import unittest
from exercises.anagram_groups import anagram_groups

CASES = [((['eat', 'Tea', 'tan', 'ate', 'nat', 'bat'],), [['eat', 'Tea', 'ate'], ['tan', 'nat'], ['bat']]), ((['', '', 'a'],), [['', ''], ['a']]), (([],), [])]
INVALID = [(None,), ([1],), ('abc',)]

class ContractTests(unittest.TestCase):
    def test_examples_and_no_input_mutation(self):
        for arguments, expected in CASES:
            with self.subTest(arguments=arguments):
                before = deepcopy(arguments)
                self.assertEqual(anagram_groups(*arguments), expected)
                self.assertEqual(arguments, before)

    def test_invalid_inputs_fail_explicitly(self):
        for arguments in INVALID:
            with self.subTest(arguments=arguments), self.assertRaises(ValueError):
                anagram_groups(*arguments)

if __name__ == "__main__":
    unittest.main()
