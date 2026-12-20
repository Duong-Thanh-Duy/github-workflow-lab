from exercises._contracts import integer

def overlapping_pairs(intervals):
    if not isinstance(intervals, (list, tuple)):
        raise ValueError("Expected intervals")
    copied = []
    for interval in intervals:
        if not isinstance(interval, (list, tuple)) or len(interval) != 2:
            raise ValueError("Expected endpoint pairs")
        start, end = interval
        integer(start); integer(end)
        if start > end:
            raise ValueError("Reversed interval")
        copied.append((start, end))
    return [(left, right) for left, first in enumerate(copied) for right in range(left + 1, len(copied))
            if max(first[0], copied[right][0]) < min(first[1], copied[right][1])]
