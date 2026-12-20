"""Contract examples and invalid-input tests for graph_components."""
from copy import deepcopy
import unittest
from exercises.graph_components import graph_components

CASES = [(({'a': ['b', 'c'], 'b': ['d'], 'c': ['d'], 'd': [], 'z': []},), [['a', 'b', 'c', 'd'], ['z']]), (({},), []), (({'b': ['a'], 'a': [], 'c': ['c']},), [['a', 'b'], ['c']])]
INVALID = [(None,), ({'a': ['missing']},), ({'': []},)]

class ContractTests(unittest.TestCase):
    def test_examples_and_no_input_mutation(self):
        for arguments, expected in CASES:
            with self.subTest(arguments=arguments):
                before = deepcopy(arguments)
                self.assertEqual(graph_components(*arguments), expected)
                self.assertEqual(arguments, before)

    def test_invalid_inputs_fail_explicitly(self):
        for arguments in INVALID:
            with self.subTest(arguments=arguments), self.assertRaises(ValueError):
                graph_components(*arguments)

if __name__ == "__main__":
    unittest.main()
