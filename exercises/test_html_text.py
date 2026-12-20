"""Contract examples and invalid-input tests for html_text."""
from copy import deepcopy
import unittest
from exercises.html_text import escape_html_text

CASES = [(('<b>A&B</b>',), '&lt;b&gt;A&amp;B&lt;/b&gt;'), (('"\'',), '&quot;&#x27;'), (('Hà Nội',), 'Hà Nội'), (('',), '')]
INVALID = [(None,), (123,), ([],)]

class ContractTests(unittest.TestCase):
    def test_examples_and_no_input_mutation(self):
        for arguments, expected in CASES:
            with self.subTest(arguments=arguments):
                before = deepcopy(arguments)
                self.assertEqual(escape_html_text(*arguments), expected)
                self.assertEqual(arguments, before)

    def test_invalid_inputs_fail_explicitly(self):
        for arguments in INVALID:
            with self.subTest(arguments=arguments), self.assertRaises(ValueError):
                escape_html_text(*arguments)

if __name__ == "__main__":
    unittest.main()
