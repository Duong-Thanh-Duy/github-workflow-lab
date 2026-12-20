import unittest

from exercises.natural_order import natural_order


class NaturalOrderTests(unittest.TestCase):
    def test_numbers_within_labels(self):
        self.assertEqual(natural_order(["file10", "file2", "file1", "file20"]),
                         ["file1", "file2", "file10", "file20"])

    def test_equivalent_numeric_runs_are_stable(self):
        self.assertEqual(natural_order(["A02", "a2", "a002", "a1"]), ["a1", "A02", "a2", "a002"])

    def test_empty_unicode_and_no_mutation(self):
        labels = ["Đường10", "", "Đường2"]
        self.assertEqual(natural_order(iter(labels)), ["", "Đường2", "Đường10"])
        self.assertEqual(labels, ["Đường10", "", "Đường2"])
        self.assertEqual(natural_order([]), [])

    def test_long_digit_runs_do_not_require_integer_conversion(self):
        long_label = "x" + "9" * 5000
        self.assertEqual(natural_order([long_label, "x10"]), ["x10", long_label])

    def test_non_text_is_rejected(self):
        with self.assertRaises(ValueError):
            natural_order(["x1", None])


if __name__ == "__main__":
    unittest.main()
