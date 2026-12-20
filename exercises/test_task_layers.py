"""Contract examples and invalid-input tests for task_layers."""
from copy import deepcopy
import unittest
from exercises.task_layers import task_layers

CASES = [(({'deploy': ['test', 'docs'], 'docs': ['build'], 'test': ['build'], 'build': []},), [['build'], ['docs', 'test'], ['deploy']]), (({},), []), (({'b': [], 'a': []},), [['a', 'b']])]
INVALID = [({'a': ['a']},), ({'a': ['b']},), (None,)]

class ContractTests(unittest.TestCase):
    def test_examples_and_no_input_mutation(self):
        for arguments, expected in CASES:
            with self.subTest(arguments=arguments):
                before = deepcopy(arguments)
                self.assertEqual(task_layers(*arguments), expected)
                self.assertEqual(arguments, before)

    def test_invalid_inputs_fail_explicitly(self):
        for arguments in INVALID:
            with self.subTest(arguments=arguments), self.assertRaises(ValueError):
                task_layers(*arguments)

if __name__ == "__main__":
    unittest.main()
