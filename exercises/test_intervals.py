import unittest

from exercises.intervals import merge_intervals


class IntervalTests(unittest.TestCase):
    def test_unsorted_nested_and_touching(self):
        self.assertEqual(merge_intervals([(8, 9), (1, 4), (2, 3), (4, 7)]), [(1, 7), (8, 9)])

    def test_empty_and_single_points(self):
        self.assertEqual(merge_intervals([]), [])
        self.assertEqual(merge_intervals([(-1, -1), (-1, -1), (0, 0)]), [(-1, -1), (0, 0)])

    def test_input_is_unchanged_and_generators_work(self):
        intervals = [(3, 4), (1, 2)]
        self.assertEqual(merge_intervals(iter(intervals)), [(1, 2), (3, 4)])
        self.assertEqual(intervals, [(3, 4), (1, 2)])

    def test_invalid_endpoints(self):
        for interval in [(4, 1), (True, 2), (1, 2.5), ("1", 2)]:
            with self.subTest(interval=interval), self.assertRaises(ValueError):
                merge_intervals([interval])


if __name__ == "__main__":
    unittest.main()
