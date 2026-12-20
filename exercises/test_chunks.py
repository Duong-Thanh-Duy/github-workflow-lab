from itertools import count
import unittest

from exercises.chunks import chunks


class ChunkTests(unittest.TestCase):
    def test_exact_partial_and_empty(self):
        self.assertEqual(list(chunks(range(5), 2)), [[0, 1], [2, 3], [4]])
        self.assertEqual(list(chunks([1, 2], 2)), [[1, 2]])
        self.assertEqual(list(chunks([], 2)), [])

    def test_infinite_input_is_consumed_lazily(self):
        source = count()
        batches = chunks(source, 3)
        self.assertEqual(next(source), 0)
        self.assertEqual(next(batches), [1, 2, 3])
        self.assertEqual(next(source), 4)

    def test_batches_are_independent_and_input_unchanged(self):
        original = [1, 2, 3]
        batches = list(chunks(original, 2))
        batches[0].append(9)
        self.assertEqual(original, [1, 2, 3])
        self.assertEqual(batches[1], [3])

    def test_validation_is_immediate(self):
        for size in [0, -1, True, 1.5]:
            with self.subTest(size=size), self.assertRaises(ValueError):
                chunks([], size)


if __name__ == "__main__":
    unittest.main()
