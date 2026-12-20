"""Contract examples and invalid-input tests for meeting_rooms."""
from copy import deepcopy
import unittest
from exercises.meeting_rooms import meeting_rooms

CASES = [(([(0, 10), (5, 15), (10, 20)],), 2), (([(1, 2), (2, 3)],), 1), (([],), 0), (([(1, 1)],), 0)]
INVALID = [(None,), ([(2, 1)],), ([(True, 2)],), ([(1,)],)]

class ContractTests(unittest.TestCase):
    def test_examples_and_no_input_mutation(self):
        for arguments, expected in CASES:
            with self.subTest(arguments=arguments):
                before = deepcopy(arguments)
                self.assertEqual(meeting_rooms(*arguments), expected)
                self.assertEqual(arguments, before)

    def test_invalid_inputs_fail_explicitly(self):
        for arguments in INVALID:
            with self.subTest(arguments=arguments), self.assertRaises(ValueError):
                meeting_rooms(*arguments)

if __name__ == "__main__":
    unittest.main()
