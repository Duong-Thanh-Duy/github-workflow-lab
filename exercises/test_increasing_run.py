"""Contract examples and invalid-input tests for increasing_run."""
from copy import deepcopy
import unittest
from exercises.increasing_run import increasing_run

CASES = [(([1, 2, 2, 3, 4, 0],), (2, 5)), (([3, 2, 1],), (0, 1)), (([],), (0, 0)), (([1, 2, 0, 1],), (0, 2))]
INVALID = [([True],), (None,), (['1'],)]

class ContractTests(unittest.TestCase):
    def test_examples_and_no_input_mutation(self):
        for arguments, expected in CASES:
            with self.subTest(arguments=arguments):
                before = deepcopy(arguments)
                self.assertEqual(increasing_run(*arguments), expected)
                self.assertEqual(arguments, before)

    def test_invalid_inputs_fail_explicitly(self):
        for arguments in INVALID:
            with self.subTest(arguments=arguments), self.assertRaises(ValueError):
                increasing_run(*arguments)

if __name__ == "__main__":
    unittest.main()
