"""A deterministic single-threaded sliding-window limiter with injected time."""

from collections import deque
import math


def _finite_number(value):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        return False
    try:
        return math.isfinite(value)
    except OverflowError:
        return False


class SlidingWindow:
    def __init__(self, limit, period):
        if type(limit) is not int or limit < 1:
            raise ValueError("limit must be a positive integer")
        if not _finite_number(period) or period <= 0:
            raise ValueError("period must be a positive finite number")
        self.limit = limit
        self.period = period
        self._accepted = deque()
        self._last_time = None

    def allow(self, now):
        if not _finite_number(now):
            raise ValueError("now must be a finite monotonic time")
        if self._last_time is not None and now < self._last_time:
            raise ValueError("Time must not go backward")
        self._last_time = now
        while self._accepted and self._accepted[0] <= now - self.period:
            self._accepted.popleft()
        if len(self._accepted) >= self.limit:
            return False
        self._accepted.append(now)
        return True
