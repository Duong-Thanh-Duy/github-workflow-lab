"""Contract examples and invalid-input tests for graph_degrees."""
from copy import deepcopy
import unittest
from exercises.graph_degrees import graph_degrees

CASES = [(({'a': ['b', 'b'], 'b': ['b'], 'c': []},), {'a': (0, 1), 'b': (2, 1), 'c': (0, 0)}), (({},), {})]
INVALID = [(None,), ({'a': ['x']},), ({'a': 'a'},)]

class ContractTests(unittest.TestCase):
    def test_examples_and_no_input_mutation(self):
        for arguments, expected in CASES:
            with self.subTest(arguments=arguments):
                before = deepcopy(arguments)
                self.assertEqual(graph_degrees(*arguments), expected)
                self.assertEqual(arguments, before)

    def test_invalid_inputs_fail_explicitly(self):
        for arguments in INVALID:
            with self.subTest(arguments=arguments), self.assertRaises(ValueError):
                graph_degrees(*arguments)

if __name__ == "__main__":
    unittest.main()
