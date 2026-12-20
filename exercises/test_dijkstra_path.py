"""Contract examples and invalid-input tests for dijkstra_path."""
from copy import deepcopy
import unittest
from exercises.dijkstra_path import dijkstra_path

CASES = [(({'a': [('b', 5), ('c', 1)], 'c': [('b', 1)], 'b': [], 'z': []}, 'a', 'b'), (2, ['a', 'c', 'b'])), (({'a': [], 'z': []}, 'a', 'z'), None), (({'a': [('a', 0)]}, 'a', 'a'), (0, ['a']))]
INVALID = [({'a': [('a', -1)]}, 'a', 'a'), ({'a': [('x', 1)]}, 'a', 'a'), ({'a': []}, 'x', 'a'), (None, 'a', 'b')]

class ContractTests(unittest.TestCase):
    def test_examples_and_no_input_mutation(self):
        for arguments, expected in CASES:
            with self.subTest(arguments=arguments):
                before = deepcopy(arguments)
                self.assertEqual(dijkstra_path(*arguments), expected)
                self.assertEqual(arguments, before)

    def test_invalid_inputs_fail_explicitly(self):
        for arguments in INVALID:
            with self.subTest(arguments=arguments), self.assertRaises(ValueError):
                dijkstra_path(*arguments)

if __name__ == "__main__":
    unittest.main()
