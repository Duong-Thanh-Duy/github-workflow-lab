"""Contract examples and invalid-input tests for monotonic_series."""
from copy import deepcopy
import unittest
from math import inf, nan
from exercises.monotonic_series import monotonic_series

CASES = [(([1, 1, 2],), 'increasing'), (([3, 2, 2],), 'decreasing'), (([1, 3, 2],), 'unordered'), (([],), 'constant'), (([7],), 'constant'), (([2, 2],), 'constant')]
INVALID = [(None,), ([True],), ([inf],)]

class ContractTests(unittest.TestCase):
    def test_examples_and_no_input_mutation(self):
        for arguments, expected in CASES:
            with self.subTest(arguments=arguments):
                before = deepcopy(arguments)
                self.assertEqual(monotonic_series(*arguments), expected)
                self.assertEqual(arguments, before)

    def test_invalid_inputs_fail_explicitly(self):
        for arguments in INVALID:
            with self.subTest(arguments=arguments), self.assertRaises(ValueError):
                monotonic_series(*arguments)

if __name__ == "__main__":
    unittest.main()
