"""Contract examples and invalid-input tests for interval_gaps."""
from copy import deepcopy
import unittest
from exercises.interval_gaps import interval_gaps

CASES = [(([(2, 4), (3, 6), (8, 12)], 0, 10), [(0, 2), (6, 8)]), (([], 0, 5), [(0, 5)]), (([(-3, 20)], 0, 5), []), (([], 1, 1), [])]
INVALID = [(None, 0, 1), ([], 2, 1), ([], True, 2), ([(4, 1)], 0, 5)]

class ContractTests(unittest.TestCase):
    def test_examples_and_no_input_mutation(self):
        for arguments, expected in CASES:
            with self.subTest(arguments=arguments):
                before = deepcopy(arguments)
                self.assertEqual(interval_gaps(*arguments), expected)
                self.assertEqual(arguments, before)

    def test_invalid_inputs_fail_explicitly(self):
        for arguments in INVALID:
            with self.subTest(arguments=arguments), self.assertRaises(ValueError):
                interval_gaps(*arguments)

if __name__ == "__main__":
    unittest.main()
