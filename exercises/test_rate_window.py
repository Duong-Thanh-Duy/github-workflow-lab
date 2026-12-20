import unittest

from exercises.rate_window import SlidingWindow


class WindowTests(unittest.TestCase):
    def test_burst_and_exact_expiry(self):
        window = SlidingWindow(2, 10)
        self.assertTrue(window.allow(0))
        self.assertTrue(window.allow(0))
        self.assertFalse(window.allow(9.999))
        self.assertTrue(window.allow(10))
        self.assertTrue(window.allow(10))
        self.assertFalse(window.allow(10))

    def test_rejected_calls_do_not_extend_window(self):
        window = SlidingWindow(1, 5)
        self.assertTrue(window.allow(100))
        self.assertFalse(window.allow(104))
        self.assertTrue(window.allow(105))

    def test_instances_are_independent_and_time_must_be_monotonic(self):
        first, second = SlidingWindow(1, 1), SlidingWindow(1, 1)
        self.assertTrue(first.allow(2))
        self.assertTrue(second.allow(2))
        with self.assertRaises(ValueError):
            first.allow(1)
        self.assertTrue(first.allow(3))

    def test_invalid_configuration_and_clock(self):
        for limit, period in [(0, 1), (True, 1), (1, 0), (1, float("inf")), (1, True)]:
            with self.subTest(limit=limit, period=period), self.assertRaises(ValueError):
                SlidingWindow(limit, period)
        for now in [None, True, float("nan"), 10 ** 400]:
            with self.subTest(now=now), self.assertRaises(ValueError):
                SlidingWindow(1, 1).allow(now)


if __name__ == "__main__":
    unittest.main()
