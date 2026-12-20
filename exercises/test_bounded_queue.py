import unittest

from exercises.bounded_queue import BoundedQueue


class QueueTests(unittest.TestCase):
    def test_fifo_and_reuse_after_pop(self):
        queue = BoundedQueue(2)
        queue.push("a")
        queue.push("b")
        self.assertEqual(queue.pop(), "a")
        queue.push("c")
        self.assertEqual((queue.pop(), queue.pop()), ("b", "c"))
        self.assertEqual(len(queue), 0)

    def test_overflow_does_not_drop_existing_item(self):
        queue = BoundedQueue(1)
        queue.push("kept")
        with self.assertRaises(OverflowError):
            queue.push("rejected")
        self.assertEqual(queue.pop(), "kept")

    def test_none_is_valid_and_instances_are_separate(self):
        first, second = BoundedQueue(1), BoundedQueue(1)
        first.push(None)
        self.assertIsNone(first.pop())
        with self.assertRaises(IndexError):
            second.pop()

    def test_invalid_capacity(self):
        for capacity in [0, -1, True, 2.5]:
            with self.subTest(capacity=capacity), self.assertRaises(ValueError):
                BoundedQueue(capacity)


if __name__ == "__main__":
    unittest.main()
