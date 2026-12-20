"""Contract examples and invalid-input tests for quarter_bounds."""
from copy import deepcopy
import unittest
from exercises.quarter_bounds import quarter_bounds

CASES = [(('2026-05-20',), ('2026-04-01', '2026-06-30')), (('2026-01-10', 11), ('2025-11-01', '2026-01-31')), (('2024-02-10', 2), ('2024-02-01', '2024-04-30'))]
INVALID = [(None,), ('2026-01-01', 13), ('2026-01-01', True), ('0001-01-01', 11)]

class ContractTests(unittest.TestCase):
    def test_examples_and_no_input_mutation(self):
        for arguments, expected in CASES:
            with self.subTest(arguments=arguments):
                before = deepcopy(arguments)
                self.assertEqual(quarter_bounds(*arguments), expected)
                self.assertEqual(arguments, before)

    def test_invalid_inputs_fail_explicitly(self):
        for arguments in INVALID:
            with self.subTest(arguments=arguments), self.assertRaises(ValueError):
                quarter_bounds(*arguments)

if __name__ == "__main__":
    unittest.main()
