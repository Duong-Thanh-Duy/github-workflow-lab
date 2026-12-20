import unittest

from exercises.slugs import make_slug


class SlugTests(unittest.TestCase):
    def test_vietnamese_and_combining_accents(self):
        self.assertEqual(make_slug("Đường đến Thành phố Hồ Chí Minh"), "duong-den-thanh-pho-ho-chi-minh")
        self.assertEqual(make_slug("Ha\u0300 No\u0323\u0302i"), "ha-noi")

    def test_punctuation_digits_and_repeated_separators(self):
        self.assertEqual(make_slug("  API / v2__Hello---World! "), "api-v2-hello-world")

    def test_truncation_and_empty_output(self):
        self.assertEqual(make_slug("abc def", max_length=4), "abc")
        self.assertEqual(make_slug("abc def", max_length=5), "abc-d")
        for label in ["", "---", "🚀", "東京"]:
            self.assertEqual(make_slug(label), "")

    def test_invalid_arguments(self):
        for label, limit in [(None, 80), ("x", 0), ("x", True), ("x", 2.5)]:
            with self.subTest(label=label, limit=limit), self.assertRaises(ValueError):
                make_slug(label, limit)


if __name__ == "__main__":
    unittest.main()
