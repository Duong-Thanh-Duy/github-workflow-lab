"""Contract examples and invalid-input tests for grid_shortest_path."""
from copy import deepcopy
import unittest
from exercises.grid_shortest_path import grid_shortest_path

CASES = [(([[0, 0], [0, 0]], (0, 0), (1, 1)), [(0, 0), (0, 1), (1, 1)]), (([[0, 1], [1, 0]], (0, 0), (1, 1)), None), (([[0]], (0, 0), (0, 0)), [(0, 0)]), (([[1]], (0, 0), (0, 0)), None)]
INVALID = [([], (0, 0), (0, 0)), ([[2]], (0, 0), (0, 0)), ([[0]], (-1, 0), (0, 0)), ([[True]], (0, 0), (0, 0))]

class ContractTests(unittest.TestCase):
    def test_examples_and_no_input_mutation(self):
        for arguments, expected in CASES:
            with self.subTest(arguments=arguments):
                before = deepcopy(arguments)
                self.assertEqual(grid_shortest_path(*arguments), expected)
                self.assertEqual(arguments, before)

    def test_invalid_inputs_fail_explicitly(self):
        for arguments in INVALID:
            with self.subTest(arguments=arguments), self.assertRaises(ValueError):
                grid_shortest_path(*arguments)

if __name__ == "__main__":
    unittest.main()
