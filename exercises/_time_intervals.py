"""Copy integer half-open intervals, discarding zero-length intervals."""

from exercises._contracts import integer


def time_intervals(intervals):
    if not isinstance(intervals, (list, tuple)):
        raise ValueError("Intervals must be a list or tuple")
    copied = []
    for interval in intervals:
        if not isinstance(interval, (list, tuple)) or len(interval) != 2:
            raise ValueError("Expected endpoint pairs")
        start, end = interval
        integer(start); integer(end)
        if start > end:
            raise ValueError("Interval is reversed")
        if start != end:
            copied.append((start, end))
    return sorted(copied)
