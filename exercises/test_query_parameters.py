import unittest
from itertools import repeat
from urllib.parse import parse_qsl, urlsplit

from exercises.query_parameters import append_query


class QueryTests(unittest.TestCase):
    def test_repeated_keys_blanks_and_fragment(self):
        self.assertEqual(append_query("https://example.com/p?a=1&a=#top", [("a", "3")]),
                         "https://example.com/p?a=1&a=&a=3#top")

    def test_unicode_and_reserved_characters_roundtrip(self):
        pairs = [("search", "Hà Nội & a=b + c"), ("", "")]
        generated = append_query("https://example.com", pairs)
        self.assertEqual(parse_qsl(urlsplit(generated).query, keep_blank_values=True), pairs)

    def test_invalid_urls_and_credentials(self):
        for url in ["/relative", "file:///tmp/a", "https://", "https://user:pass@example.com",
                    "https://example.com:bad", "https://example.com/ a", "\nhttps://example.com"]:
            with self.subTest(url=url), self.assertRaises(ValueError):
                append_query(url, [])

    def test_pair_validation_and_limit(self):
        with self.assertRaises(ValueError):
            append_query("https://example.com", [("a", 1)])
        with self.assertRaises(ValueError):
            append_query("https://example.com", [("a", "b")] * 1001)
        with self.assertRaises(ValueError):
            append_query("https://example.com", repeat(("a", "b")))


if __name__ == "__main__":
    unittest.main()
