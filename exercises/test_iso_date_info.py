"""Contract examples and invalid-input tests for iso_date_info."""
from copy import deepcopy
import unittest
from exercises.iso_date_info import iso_date_info

CASES = [(('2021-01-01',), (2021, 1, 1, 4, 2020, 53)), (('2026-12-20',), (2026, 12, 20, 6, 2026, 51)), (('2024-02-29',), (2024, 2, 29, 3, 2024, 9))]
INVALID = [(None,), ('2026-2-01',), ('2026-02-29',), ('20260101',)]

class ContractTests(unittest.TestCase):
    def test_examples_and_no_input_mutation(self):
        for arguments, expected in CASES:
            with self.subTest(arguments=arguments):
                before = deepcopy(arguments)
                self.assertEqual(iso_date_info(*arguments), expected)
                self.assertEqual(arguments, before)

    def test_invalid_inputs_fail_explicitly(self):
        for arguments in INVALID:
            with self.subTest(arguments=arguments), self.assertRaises(ValueError):
                iso_date_info(*arguments)

if __name__ == "__main__":
    unittest.main()
