"""Contract examples and invalid-input tests for common_prefix."""
from copy import deepcopy
import unittest
from exercises.common_prefix import common_prefix

CASES = [((['flower', 'flow', 'flight'],), 'fl'), ((['dog', 'cat'],), ''), (([],), ''), ((['Đường', 'Đưa'],), 'Đư'), ((['', 'x'],), '')]
INVALID = [(None,), (['a', 1],), ('abc',)]

class ContractTests(unittest.TestCase):
    def test_examples_and_no_input_mutation(self):
        for arguments, expected in CASES:
            with self.subTest(arguments=arguments):
                before = deepcopy(arguments)
                self.assertEqual(common_prefix(*arguments), expected)
                self.assertEqual(arguments, before)

    def test_invalid_inputs_fail_explicitly(self):
        for arguments in INVALID:
            with self.subTest(arguments=arguments), self.assertRaises(ValueError):
                common_prefix(*arguments)

if __name__ == "__main__":
    unittest.main()
