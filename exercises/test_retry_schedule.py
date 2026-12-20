import unittest

from exercises.retry_schedule import retry_delays


class RetryTests(unittest.TestCase):
    def test_exponential_growth_and_cap(self):
        self.assertEqual(retry_delays(6, initial=2, cap=10), [2, 4, 8, 10, 10, 10])

    def test_zero_attempts_zero_delay_and_constant_schedule(self):
        self.assertEqual(retry_delays(0), [])
        self.assertEqual(retry_delays(3, initial=0), [0, 0, 0])
        self.assertEqual(retry_delays(3, initial=5, multiplier=1, cap=2), [2, 2, 2])

    def test_extreme_multiplier_is_capped(self):
        self.assertEqual(retry_delays(3, initial=1e300, multiplier=1e300, cap=1e301),
                         [1e300, 1e301, 1e301])

    def test_invalid_configuration(self):
        for kwargs in [{"attempts": -1}, {"attempts": True}, {"attempts": 10001},
                       {"initial": -1}, {"multiplier": 0.5}, {"cap": float("nan")},
                       {"initial": float("inf")}, {"cap": "60"}, {"initial": 10 ** 400}]:
            arguments = {"attempts": 3, **kwargs}
            with self.subTest(kwargs=kwargs), self.assertRaises(ValueError):
                retry_delays(**arguments)


if __name__ == "__main__":
    unittest.main()
