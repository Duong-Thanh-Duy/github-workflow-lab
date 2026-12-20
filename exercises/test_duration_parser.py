import unittest

from exercises.duration_parser import duration_seconds


class DurationTests(unittest.TestCase):
    def test_combined_and_single_units(self):
        self.assertEqual(duration_seconds("1d2h30m5s"), 95405)
        self.assertEqual(duration_seconds("90m"), 5400)
        self.assertEqual(duration_seconds("0s"), 0)
        self.assertEqual(duration_seconds("2h5s"), 7205)

    def test_zero_padded_units(self):
        self.assertEqual(duration_seconds("001h002m"), 3720)

    def test_reject_ambiguous_or_malformed_inputs(self):
        for text in ["", "1", "1m2h", "1h1h", "-1s", "1.5h", "1H", " 1h", "1h ", "1h\n", "١s", None]:
            with self.subTest(text=text), self.assertRaises(ValueError):
                duration_seconds(text)

    def test_component_length_is_bounded(self):
        self.assertEqual(duration_seconds("999999s"), 999999)
        with self.assertRaises(ValueError):
            duration_seconds("1000000s")


if __name__ == "__main__":
    unittest.main()
