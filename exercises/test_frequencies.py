import unittest

from exercises.frequencies import word_frequencies


class FrequencyTests(unittest.TestCase):
    def test_casefold_punctuation_and_digits(self):
        self.assertEqual(word_frequencies("Hello, HELLO! API_v2 42 42"),
                         {"hello": 2, "api": 1, "v2": 1, "42": 2})

    def test_vietnamese_and_decomposed_text(self):
        self.assertEqual(word_frequencies("Hà HA\u0300 Nội"), {"hà": 2, "nội": 1})

    def test_apostrophes_are_internal(self):
        self.assertEqual(word_frequencies("'don't' DON’T can't"), {"don't": 2, "can't": 1})

    def test_empty_and_non_text(self):
        self.assertEqual(word_frequencies(" 🚀 ___ "), {})
        with self.assertRaises(ValueError):
            word_frequencies(None)


if __name__ == "__main__":
    unittest.main()
