import unittest

from exercises.rotate_list import rotate_right


class RotationTests(unittest.TestCase):
    def test_positive_negative_and_large_offsets(self):
        self.assertEqual(rotate_right([1, 2, 3, 4], 1), [4, 1, 2, 3])
        self.assertEqual(rotate_right([1, 2, 3, 4], -1), [2, 3, 4, 1])
        self.assertEqual(rotate_right([1, 2, 3, 4], 9), [4, 1, 2, 3])

    def test_empty_single_and_identity_return_fresh_lists(self):
        self.assertEqual(rotate_right([], 100), [])
        original = [1]
        rotated = rotate_right(original, 0)
        self.assertEqual(rotated, original)
        self.assertIsNot(rotated, original)

    def test_inverse_and_no_mutation(self):
        original = [1, 2, 3, 4, 5]
        for offset in range(-12, 13):
            self.assertEqual(rotate_right(rotate_right(iter(original), offset), -offset), original)
        self.assertEqual(original, [1, 2, 3, 4, 5])

    def test_offset_validation(self):
        for offset in [True, 1.5, None]:
            with self.subTest(offset=offset), self.assertRaises(ValueError):
                rotate_right([], offset)


if __name__ == "__main__":
    unittest.main()
