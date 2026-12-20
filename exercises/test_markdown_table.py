"""Contract examples and invalid-input tests for markdown_table."""
from copy import deepcopy
import unittest
from exercises.markdown_table import markdown_table

CASES = [((['A', 'B'], [['x|y', '<z>\nq']]), '| A | B |\n| --- | --- |\n| x\\|y | &lt;z&gt;<br>q |'), ((['A'], []), '| A |\n| --- |')]
INVALID = [([], []), (['a'], [['x', 'y']]), (['a'], [[None]]), (None, [])]

class ContractTests(unittest.TestCase):
    def test_examples_and_no_input_mutation(self):
        for arguments, expected in CASES:
            with self.subTest(arguments=arguments):
                before = deepcopy(arguments)
                self.assertEqual(markdown_table(*arguments), expected)
                self.assertEqual(arguments, before)

    def test_invalid_inputs_fail_explicitly(self):
        for arguments in INVALID:
            with self.subTest(arguments=arguments), self.assertRaises(ValueError):
                markdown_table(*arguments)

if __name__ == "__main__":
    unittest.main()
