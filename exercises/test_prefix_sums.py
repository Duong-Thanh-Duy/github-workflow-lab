"""Contract examples and invalid-input tests for prefix_sums."""
from copy import deepcopy
import unittest
from exercises.prefix_sums import prefix_sums

CASES = [(([2, -1, 4],), [0, 2, 1, 5]), (([],), [0]), (([0, 0],), [0, 0, 0])]
INVALID = [([1, True],), ([1.5],), (None,)]

class ContractTests(unittest.TestCase):
    def test_examples_and_no_input_mutation(self):
        for arguments, expected in CASES:
            with self.subTest(arguments=arguments):
                before = deepcopy(arguments)
                self.assertEqual(prefix_sums(*arguments), expected)
                self.assertEqual(arguments, before)

    def test_invalid_inputs_fail_explicitly(self):
        for arguments in INVALID:
            with self.subTest(arguments=arguments), self.assertRaises(ValueError):
                prefix_sums(*arguments)

if __name__ == "__main__":
    unittest.main()
