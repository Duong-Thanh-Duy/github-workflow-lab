"""Contract examples and invalid-input tests for week_start."""
from copy import deepcopy
import unittest
from exercises.week_start import week_start

CASES = [(('2026-12-20',), '2026-12-14'), (('2026-12-20', 6), '2026-12-20'), (('2027-01-01',), '2026-12-28')]
INVALID = [(None,), ('2026-01-01', 7), ('2026-01-01', True), ('0001-01-01', 6)]

class ContractTests(unittest.TestCase):
    def test_examples_and_no_input_mutation(self):
        for arguments, expected in CASES:
            with self.subTest(arguments=arguments):
                before = deepcopy(arguments)
                self.assertEqual(week_start(*arguments), expected)
                self.assertEqual(arguments, before)

    def test_invalid_inputs_fail_explicitly(self):
        for arguments in INVALID:
            with self.subTest(arguments=arguments), self.assertRaises(ValueError):
                week_start(*arguments)

if __name__ == "__main__":
    unittest.main()
