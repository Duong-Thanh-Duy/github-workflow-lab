"""Contract examples and invalid-input tests for grid_flood_fill."""
from copy import deepcopy
import unittest
from exercises.grid_flood_fill import flood_fill

CASES = [(([[1, 1, 0], [1, 0, 0]], (0, 0), 2), [[2, 2, 0], [2, 0, 0]]), (([[1, 0], [0, 1]], (0, 0), 3), [[3, 0], [0, 1]]), (([[1]], (0, 0), 1), [[1]])]
INVALID = [(None, (0, 0), 1), ([[]], (0, 0), 1), ([[1], [2, 3]], (0, 0), 1), ([[1]], (1, 0), 2), ([[1]], (True, 0), 2)]

class ContractTests(unittest.TestCase):
    def test_examples_and_no_input_mutation(self):
        for arguments, expected in CASES:
            with self.subTest(arguments=arguments):
                before = deepcopy(arguments)
                self.assertEqual(flood_fill(*arguments), expected)
                self.assertEqual(arguments, before)

    def test_invalid_inputs_fail_explicitly(self):
        for arguments in INVALID:
            with self.subTest(arguments=arguments), self.assertRaises(ValueError):
                flood_fill(*arguments)

if __name__ == "__main__":
    unittest.main()
