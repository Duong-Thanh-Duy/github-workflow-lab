"""Contract examples and invalid-input tests for run_length_decode."""
from copy import deepcopy
import unittest
from exercises.run_length_decode import run_length_decode

CASES = [(([('a', 3), ('b', 2)],), 'aaabb'), (([], 0), ''), (([('đ', 2)], 2), 'đđ')]
INVALID = [([('a', 3)], 2), ([('ab', 1)],), ([('a', 0)],), ([('a', True)],), (None,)]

class ContractTests(unittest.TestCase):
    def test_examples_and_no_input_mutation(self):
        for arguments, expected in CASES:
            with self.subTest(arguments=arguments):
                before = deepcopy(arguments)
                self.assertEqual(run_length_decode(*arguments), expected)
                self.assertEqual(arguments, before)

    def test_invalid_inputs_fail_explicitly(self):
        for arguments in INVALID:
            with self.subTest(arguments=arguments), self.assertRaises(ValueError):
                run_length_decode(*arguments)

if __name__ == "__main__":
    unittest.main()
