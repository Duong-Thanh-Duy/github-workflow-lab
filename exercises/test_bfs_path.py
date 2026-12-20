"""Contract examples and invalid-input tests for bfs_path."""
from copy import deepcopy
import unittest
from exercises.bfs_path import bfs_path

CASES = [(({'a': ['b', 'c'], 'b': ['d'], 'c': ['d'], 'd': [], 'z': []}, 'a', 'd'), ['a', 'b', 'd']), (({'a': ['b', 'c'], 'b': ['d'], 'c': ['d'], 'd': [], 'z': []}, 'a', 'z'), None), (({'a': ['b', 'c'], 'b': ['d'], 'c': ['d'], 'd': [], 'z': []}, 'a', 'a'), ['a']), (({'a': ['b'], 'b': ['a']}, 'b', 'a'), ['b', 'a'])]
INVALID = [({'a': ['b', 'c'], 'b': ['d'], 'c': ['d'], 'd': [], 'z': []}, 'missing', 'a'), ({'a': ['b']}, 'a', 'a'), (None, 'a', 'b'), ({'a': 'a'}, 'a', 'a')]

class ContractTests(unittest.TestCase):
    def test_examples_and_no_input_mutation(self):
        for arguments, expected in CASES:
            with self.subTest(arguments=arguments):
                before = deepcopy(arguments)
                self.assertEqual(bfs_path(*arguments), expected)
                self.assertEqual(arguments, before)

    def test_invalid_inputs_fail_explicitly(self):
        for arguments in INVALID:
            with self.subTest(arguments=arguments), self.assertRaises(ValueError):
                bfs_path(*arguments)

if __name__ == "__main__":
    unittest.main()
