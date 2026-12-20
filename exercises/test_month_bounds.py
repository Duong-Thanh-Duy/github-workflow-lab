"""Contract examples and invalid-input tests for month_bounds."""
from copy import deepcopy
import unittest
from exercises.month_bounds import month_bounds

CASES = [(('2024-02-15',), ('2024-02-01', '2024-02-29')), (('2025-02-01',), ('2025-02-01', '2025-02-28')), (('9999-12-31',), ('9999-12-01', '9999-12-31'))]
INVALID = [(None,), ('2026-13-01',), ('20260101',)]

class ContractTests(unittest.TestCase):
    def test_examples_and_no_input_mutation(self):
        for arguments, expected in CASES:
            with self.subTest(arguments=arguments):
                before = deepcopy(arguments)
                self.assertEqual(month_bounds(*arguments), expected)
                self.assertEqual(arguments, before)

    def test_invalid_inputs_fail_explicitly(self):
        for arguments in INVALID:
            with self.subTest(arguments=arguments), self.assertRaises(ValueError):
                month_bounds(*arguments)

if __name__ == "__main__":
    unittest.main()
