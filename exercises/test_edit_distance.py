import unittest

from exercises.edit_distance import edit_distance


class DistanceTests(unittest.TestCase):
    def test_known_insert_delete_and_replace_examples(self):
        for first, second, expected in [("kitten", "sitting", 3), ("flaw", "lawn", 2),
                                         ("", "abc", 3), ("same", "same", 0), ("ab", "ba", 2)]:
            with self.subTest(first=first, second=second):
                self.assertEqual(edit_distance(first, second), expected)

    def test_symmetry_and_length_bound(self):
        words = ["", "a", "book", "back", "sách"]
        for first in words:
            for second in words:
                distance = edit_distance(first, second)
                self.assertEqual(distance, edit_distance(second, first))
                self.assertGreaterEqual(distance, abs(len(first) - len(second)))

    def test_unicode_is_compared_by_codepoint(self):
        self.assertEqual(edit_distance("cá", "ca"), 1)
        self.assertEqual(edit_distance("á", "a\u0301"), 2)

    def test_invalid_type(self):
        with self.assertRaises(ValueError):
            edit_distance(None, "text")


if __name__ == "__main__":
    unittest.main()
