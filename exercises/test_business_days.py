"""Contract examples and invalid-input tests for business_days."""
from copy import deepcopy
import unittest
from exercises.business_days import business_days

CASES = [(('2026-12-18', '2026-12-22'), ['2026-12-18', '2026-12-21', '2026-12-22']), (('2026-12-18', '2026-12-22', ['2026-12-21']), ['2026-12-18', '2026-12-22']), (('2026-12-19', '2026-12-20'), [])]
INVALID = [('2026-01-02', '2026-01-01'), ('2026-02-30', '2026-03-01'), (None, '2026-01-01'), ('20260101', '2026-01-02'), ('2000-01-01', '2026-01-01')]

class ContractTests(unittest.TestCase):
    def test_examples_and_no_input_mutation(self):
        for arguments, expected in CASES:
            with self.subTest(arguments=arguments):
                before = deepcopy(arguments)
                self.assertEqual(business_days(*arguments), expected)
                self.assertEqual(arguments, before)

    def test_invalid_inputs_fail_explicitly(self):
        for arguments in INVALID:
            with self.subTest(arguments=arguments), self.assertRaises(ValueError):
                business_days(*arguments)

if __name__ == "__main__":
    unittest.main()
