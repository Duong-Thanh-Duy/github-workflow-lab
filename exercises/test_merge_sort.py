"""Contract examples and invalid-input tests for merge_sort."""
from copy import deepcopy
import unittest
from exercises.merge_sort import merge_sort

CASES = [(([],), []), (([3, -1, 2, 3, 0],), [-1, 0, 2, 3, 3]), (([1],), [1]), (([4, 3, 2, 1],), [1, 2, 3, 4])]
INVALID = [([1, True],), ([1.5],), (None,)]

class ContractTests(unittest.TestCase):
    def test_examples_and_no_input_mutation(self):
        for arguments, expected in CASES:
            with self.subTest(arguments=arguments):
                before = deepcopy(arguments)
                self.assertEqual(merge_sort(*arguments), expected)
                self.assertEqual(arguments, before)

    def test_invalid_inputs_fail_explicitly(self):
        for arguments in INVALID:
            with self.subTest(arguments=arguments), self.assertRaises(ValueError):
                merge_sort(*arguments)

if __name__ == "__main__":
    unittest.main()
