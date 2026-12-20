import unittest

from exercises.byte_size import parse_byte_size


class ByteSizeTests(unittest.TestCase):
    def test_decimal_and_binary_units_differ(self):
        self.assertEqual(parse_byte_size("1KB"), 1000)
        self.assertEqual(parse_byte_size("1 KiB"), 1024)
        self.assertEqual(parse_byte_size("2MiB"), 2097152)
        self.assertEqual(parse_byte_size("3GB"), 3000000000)
        self.assertEqual(parse_byte_size("1GiB"), 1073741824)

    def test_zero_bytes_and_padded_integer(self):
        self.assertEqual(parse_byte_size("0 B"), 0)
        self.assertEqual(parse_byte_size("001MB"), 1000000)

    def test_invalid_or_ambiguous_units(self):
        for text in ["1", "1kb", "1K", "1TB", "1.5 MB", "-1B", " 1B", "1  B", "1B\n", None]:
            with self.subTest(text=text), self.assertRaises(ValueError):
                parse_byte_size(text)

    def test_integer_length_limit(self):
        self.assertEqual(parse_byte_size("999999999999B"), 999999999999)
        with self.assertRaises(ValueError):
            parse_byte_size("1000000000000B")


if __name__ == "__main__":
    unittest.main()
