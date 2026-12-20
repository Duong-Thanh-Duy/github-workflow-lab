"""Contract examples and invalid-input tests for overlapping_pairs."""
from copy import deepcopy
import unittest
from exercises.overlapping_pairs import overlapping_pairs

CASES = [(([(0, 5), (3, 7), (5, 8), (4, 4)],), [(0, 1), (1, 2)]), (([],), []), (([(1, 2), (1, 2)],), [(0, 1)])]
INVALID = [(None,), ([(2, 1)],), ([(False, 2)],), ([(1,)],)]

class ContractTests(unittest.TestCase):
    def test_examples_and_no_input_mutation(self):
        for arguments, expected in CASES:
            with self.subTest(arguments=arguments):
                before = deepcopy(arguments)
                self.assertEqual(overlapping_pairs(*arguments), expected)
                self.assertEqual(arguments, before)

    def test_invalid_inputs_fail_explicitly(self):
        for arguments in INVALID:
            with self.subTest(arguments=arguments), self.assertRaises(ValueError):
                overlapping_pairs(*arguments)

if __name__ == "__main__":
    unittest.main()
