import unittest

from exercises.delimiters import balanced_delimiters


class DelimiterTests(unittest.TestCase):
    def test_empty_text_and_valid_nesting(self):
        for text in ["", "Hà Nội", "a(b[c]{d})", "()[]{}", "(((())))"]:
            with self.subTest(text=text):
                self.assertTrue(balanced_delimiters(text))

    def test_crossed_missing_or_extra_delimiters(self):
        for text in ["([)]", "(", ")", "(()", "a{b]", "()}"]:
            with self.subTest(text=text):
                self.assertFalse(balanced_delimiters(text))

    def test_quotes_are_not_parsed_as_programming_language(self):
        self.assertFalse(balanced_delimiters('"("'))

    def test_deep_nesting_and_invalid_type(self):
        self.assertTrue(balanced_delimiters("(" * 3000 + ")" * 3000))
        with self.assertRaises(ValueError):
            balanced_delimiters(None)


if __name__ == "__main__":
    unittest.main()
