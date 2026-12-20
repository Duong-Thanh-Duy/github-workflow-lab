"""Contract examples and invalid-input tests for run_length_encode."""
from copy import deepcopy
import unittest
from exercises.run_length_encode import run_length_encode

CASES = [(('aaabbca',), [('a', 3), ('b', 2), ('c', 1), ('a', 1)]), (('',), []), (('đđ🚀',), [('đ', 2), ('🚀', 1)])]
INVALID = [(None,), (['a'],), (True,)]

class ContractTests(unittest.TestCase):
    def test_examples_and_no_input_mutation(self):
        for arguments, expected in CASES:
            with self.subTest(arguments=arguments):
                before = deepcopy(arguments)
                self.assertEqual(run_length_encode(*arguments), expected)
                self.assertEqual(arguments, before)

    def test_invalid_inputs_fail_explicitly(self):
        for arguments in INVALID:
            with self.subTest(arguments=arguments), self.assertRaises(ValueError):
                run_length_encode(*arguments)

if __name__ == "__main__":
    unittest.main()
