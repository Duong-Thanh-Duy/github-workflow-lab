from datetime import date, datetime
import unittest

from exercises.date_ranges import inclusive_dates


class DateRangeTests(unittest.TestCase):
    def test_leap_day_and_month_boundary(self):
        self.assertEqual(inclusive_dates(date(2024, 2, 28), date(2024, 3, 1)),
                         [date(2024, 2, 28), date(2024, 2, 29), date(2024, 3, 1)])

    def test_inclusive_single_day_and_maximum_date(self):
        self.assertEqual(inclusive_dates(date.max, date.max), [date.max])
        self.assertEqual(inclusive_dates(date(2026, 12, 31), date(2027, 1, 1)),
                         [date(2026, 12, 31), date(2027, 1, 1)])

    def test_reversed_and_bounded_ranges(self):
        with self.assertRaises(ValueError):
            inclusive_dates(date(2026, 1, 2), date(2026, 1, 1))
        with self.assertRaises(ValueError):
            inclusive_dates(date(2026, 1, 1), date(2026, 1, 3), max_days=2)

    def test_invalid_types(self):
        for start, end, limit in [(None, date(2026, 1, 2), 10), (datetime(2026, 1, 1), date(2026, 1, 2), 10),
                                  (date.min, date.min, True), (date.min, date.min, 0)]:
            with self.subTest(start=start, limit=limit), self.assertRaises(ValueError):
                inclusive_dates(start, end, limit)


if __name__ == "__main__":
    unittest.main()
