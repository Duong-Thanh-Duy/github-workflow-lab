import unittest

from exercises.moving_average import moving_average


class MovingAverageTests(unittest.TestCase):
    def test_trailing_complete_windows(self):
        self.assertEqual(moving_average([2, 4, 6, 8], 2), [3, 5, 7])

    def test_empty_short_and_single_sample_windows(self):
        self.assertEqual(moving_average([], 3), [])
        self.assertEqual(moving_average([1, 2], 3), [])
        self.assertEqual(moving_average(iter([1, -2, 3]), 1), [1, -2, 3])

    def test_large_samples_do_not_overflow_mean(self):
        self.assertEqual(moving_average([1e308, 1e308], 2), [1e308])
        self.assertEqual(moving_average([1e308, -1e308], 2), [0])

    def test_invalid_window_and_samples(self):
        for window in [0, -1, True, 1.5]:
            with self.subTest(window=window), self.assertRaises(ValueError):
                moving_average([], window)
        for sample in [True, None, "3", float("nan"), float("inf"), 10 ** 400]:
            with self.subTest(sample=sample), self.assertRaises(ValueError):
                moving_average([sample], 1)


if __name__ == "__main__":
    unittest.main()
