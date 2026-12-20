"""Contract examples and invalid-input tests for interval_intersection."""
from copy import deepcopy
import unittest
from exercises.interval_intersection import interval_intersection

CASES = [(([(0, 3), (5, 8)], [(2, 6)]), [(2, 3), (5, 6)]), (([(1, 2)], [(2, 3)]), []), (([], []), [])]
INVALID = [([(1, 4), (2, 5)], []), (None, []), ([(2, 1)], [])]

class ContractTests(unittest.TestCase):
    def test_examples_and_no_input_mutation(self):
        for arguments, expected in CASES:
            with self.subTest(arguments=arguments):
                before = deepcopy(arguments)
                self.assertEqual(interval_intersection(*arguments), expected)
                self.assertEqual(arguments, before)

    def test_invalid_inputs_fail_explicitly(self):
        for arguments in INVALID:
            with self.subTest(arguments=arguments), self.assertRaises(ValueError):
                interval_intersection(*arguments)

if __name__ == "__main__":
    unittest.main()
