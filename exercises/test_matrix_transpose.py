import unittest

from exercises.matrix_transpose import transpose


class TransposeTests(unittest.TestCase):
    def test_rectangular_and_single_column(self):
        self.assertEqual(transpose([[1, 2, 3], [4, 5, 6]]), [[1, 4], [2, 5], [3, 6]])
        self.assertEqual(transpose([[1], [2]]), [[1, 2]])

    def test_empty_shapes(self):
        self.assertEqual(transpose([]), [])
        self.assertEqual(transpose([[], []]), [])

    def test_ragged_input_is_not_silently_truncated(self):
        for rows in [[[1, 2], [3]], [[], [1]]]:
            with self.subTest(rows=rows), self.assertRaises(ValueError):
                transpose(rows)

    def test_generators_and_no_row_aliasing(self):
        original = [[1, 2], [3, 4]]
        transformed = transpose(iter(iter(row) for row in original))
        transformed[0].append(5)
        self.assertEqual(original, [[1, 2], [3, 4]])
        self.assertEqual(transformed[1], [2, 4])


if __name__ == "__main__":
    unittest.main()
