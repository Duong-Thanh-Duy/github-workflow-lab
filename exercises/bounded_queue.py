"""A nonblocking bounded FIFO that reports overflow instead of dropping items."""

from collections import deque


class BoundedQueue:
    def __init__(self, capacity):
        if type(capacity) is not int or capacity < 1:
            raise ValueError("capacity must be a positive integer")
        self.capacity = capacity
        self._items = deque()

    def push(self, item):
        if len(self._items) == self.capacity:
            raise OverflowError("Queue is full")
        self._items.append(item)

    def pop(self):
        if not self._items:
            raise IndexError("Queue is empty")
        return self._items.popleft()

    def __len__(self):
        return len(self._items)
