"""Contract examples and invalid-input tests for radix_sort."""
from copy import deepcopy
import unittest
from exercises.radix_sort import radix_sort

CASES = [(([],), []), (([170, 45, 75, 90, 802, 24, 2, 66],), [2, 24, 45, 66, 75, 90, 170, 802]), (([0, 0, 1],), [0, 0, 1])]
INVALID = [([1, True],), ([1.5],), (None,), ([-1],)]

class ContractTests(unittest.TestCase):
    def test_examples_and_no_input_mutation(self):
        for arguments, expected in CASES:
            with self.subTest(arguments=arguments):
                before = deepcopy(arguments)
                self.assertEqual(radix_sort(*arguments), expected)
                self.assertEqual(arguments, before)

    def test_invalid_inputs_fail_explicitly(self):
        for arguments in INVALID:
            with self.subTest(arguments=arguments), self.assertRaises(ValueError):
                radix_sort(*arguments)

if __name__ == "__main__":
    unittest.main()
