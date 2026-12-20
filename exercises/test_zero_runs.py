"""Contract examples and invalid-input tests for zero_runs."""
from copy import deepcopy
import unittest
from exercises.zero_runs import zero_runs

CASES = [(([0, 0, 2, 0, 3, 0, 0],), [(0, 2), (3, 4), (5, 7)]), (([],), []), (([1, -1],), []), (([0],), [(0, 1)])]
INVALID = [([False],), (None,), ([0.0],)]

class ContractTests(unittest.TestCase):
    def test_examples_and_no_input_mutation(self):
        for arguments, expected in CASES:
            with self.subTest(arguments=arguments):
                before = deepcopy(arguments)
                self.assertEqual(zero_runs(*arguments), expected)
                self.assertEqual(arguments, before)

    def test_invalid_inputs_fail_explicitly(self):
        for arguments in INVALID:
            with self.subTest(arguments=arguments), self.assertRaises(ValueError):
                zero_runs(*arguments)

if __name__ == "__main__":
    unittest.main()
