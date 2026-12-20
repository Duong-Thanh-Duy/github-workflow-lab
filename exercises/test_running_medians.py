"""Contract examples and invalid-input tests for running_medians."""
from copy import deepcopy
import unittest
from exercises.running_medians import running_medians

CASES = [(([2, 4, 1, 3],), [2, 3, 2, 2.5]), (([-3, -1],), [-3, -2]), (([],), []), (([0, 0],), [0, 0])]
INVALID = [([1, True],), ([1.5],), (None,)]

class ContractTests(unittest.TestCase):
    def test_examples_and_no_input_mutation(self):
        for arguments, expected in CASES:
            with self.subTest(arguments=arguments):
                before = deepcopy(arguments)
                self.assertEqual(running_medians(*arguments), expected)
                self.assertEqual(arguments, before)

    def test_invalid_inputs_fail_explicitly(self):
        for arguments in INVALID:
            with self.subTest(arguments=arguments), self.assertRaises(ValueError):
                running_medians(*arguments)

if __name__ == "__main__":
    unittest.main()
