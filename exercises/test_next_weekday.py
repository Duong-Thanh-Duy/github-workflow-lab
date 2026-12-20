"""Contract examples and invalid-input tests for next_weekday."""
from copy import deepcopy
import unittest
from exercises.next_weekday import next_weekday

CASES = [(('2026-12-20', 0), '2026-12-21'), (('2026-12-20', 6), '2026-12-27'), (('2026-12-20', 6, True), '2026-12-20')]
INVALID = [(None, 0), ('2026-01-01', -1), ('2026-01-01', True), ('9999-12-31', 0)]

class ContractTests(unittest.TestCase):
    def test_examples_and_no_input_mutation(self):
        for arguments, expected in CASES:
            with self.subTest(arguments=arguments):
                before = deepcopy(arguments)
                self.assertEqual(next_weekday(*arguments), expected)
                self.assertEqual(arguments, before)

    def test_invalid_inputs_fail_explicitly(self):
        for arguments in INVALID:
            with self.subTest(arguments=arguments), self.assertRaises(ValueError):
                next_weekday(*arguments)

if __name__ == "__main__":
    unittest.main()
