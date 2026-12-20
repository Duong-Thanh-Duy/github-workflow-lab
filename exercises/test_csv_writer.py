"""Contract examples and invalid-input tests for csv_writer."""
from copy import deepcopy
import unittest
from exercises.csv_writer import write_csv

CASES = [((['name', 'note'], [['Duy', 'a,b']]), 'name,note\nDuy,"a,b"\n'), ((['value'], [['=1+1']]), "value\n'=1+1\n"), ((['x'], [['-2']], False), 'x\n-2\n')]
INVALID = [([], []), (['a'], [['a', 'b']]), (['a'], [[None]]), (['a'], [], 'yes')]

class ContractTests(unittest.TestCase):
    def test_examples_and_no_input_mutation(self):
        for arguments, expected in CASES:
            with self.subTest(arguments=arguments):
                before = deepcopy(arguments)
                self.assertEqual(write_csv(*arguments), expected)
                self.assertEqual(arguments, before)

    def test_invalid_inputs_fail_explicitly(self):
        for arguments in INVALID:
            with self.subTest(arguments=arguments), self.assertRaises(ValueError):
                write_csv(*arguments)

if __name__ == "__main__":
    unittest.main()
