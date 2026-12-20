"""Contract examples and invalid-input tests for counting_sort."""
from copy import deepcopy
import unittest
from exercises.counting_sort import counting_sort

CASES = [(([],), []), (([3, -1, 2, 3, 0],), [-1, 0, 2, 3, 3]), (([1],), [1]), (([4, 3, 2, 1],), [1, 2, 3, 4])]
INVALID = [([1, True],), ([1.5],), (None,), ([0, 100001],)]

class ContractTests(unittest.TestCase):
    def test_examples_and_no_input_mutation(self):
        for arguments, expected in CASES:
            with self.subTest(arguments=arguments):
                before = deepcopy(arguments)
                self.assertEqual(counting_sort(*arguments), expected)
                self.assertEqual(arguments, before)

    def test_invalid_inputs_fail_explicitly(self):
        for arguments in INVALID:
            with self.subTest(arguments=arguments), self.assertRaises(ValueError):
                counting_sort(*arguments)

if __name__ == "__main__":
    unittest.main()
