import unittest

from exercises.consecutive_ranges import consecutive_ranges


class RangeTests(unittest.TestCase):
    def test_unsorted_duplicates_and_negatives(self):
        self.assertEqual(consecutive_ranges([3, -2, 2, -1, 3, 8, 0]), [(-2, 0), (2, 3), (8, 8)])

    def test_empty_single_and_generator(self):
        self.assertEqual(consecutive_ranges([]), [])
        self.assertEqual(consecutive_ranges([7]), [(7, 7)])
        self.assertEqual(consecutive_ranges(iter([1, 2, 4])), [(1, 2), (4, 4)])

    def test_reconstructed_values_equal_unique_source(self):
        values = [5, 1, 2, 4, 4, 10, -1]
        rebuilt = [value for start, end in consecutive_ranges(values) for value in range(start, end + 1)]
        self.assertEqual(rebuilt, sorted(set(values)))

    def test_non_integer_values(self):
        for value in [True, "2", 2.0, None]:
            with self.subTest(value=value), self.assertRaises(ValueError):
                consecutive_ranges([value])


if __name__ == "__main__":
    unittest.main()
