"""Contract examples and invalid-input tests for interval_coverage."""
from copy import deepcopy
import unittest
from exercises.interval_coverage import interval_coverage

CASES = [(([(0, 5), (2, 8), (10, 12)],), 10), (([(-3, -1), (-1, 2)],), 5), (([],), 0), (([(2, 2)],), 0)]
INVALID = [(None,), ([(2, 1)],), ([(1.5, 3)],)]

class ContractTests(unittest.TestCase):
    def test_examples_and_no_input_mutation(self):
        for arguments, expected in CASES:
            with self.subTest(arguments=arguments):
                before = deepcopy(arguments)
                self.assertEqual(interval_coverage(*arguments), expected)
                self.assertEqual(arguments, before)

    def test_invalid_inputs_fail_explicitly(self):
        for arguments in INVALID:
            with self.subTest(arguments=arguments), self.assertRaises(ValueError):
                interval_coverage(*arguments)

if __name__ == "__main__":
    unittest.main()
