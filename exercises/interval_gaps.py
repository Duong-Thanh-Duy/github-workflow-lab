from exercises._contracts import integer
from exercises._time_intervals import time_intervals

def interval_gaps(busy, start, end):
    integer(start); integer(end)
    if start > end:
        raise ValueError("Reversed window")
    intervals, gaps, cursor = time_intervals(busy), [], start
    for left, right in intervals:
        left, right = max(left, start), min(right, end)
        if right <= cursor or left >= end:
            continue
        if left > cursor:
            gaps.append((cursor, left))
        cursor = max(cursor, right)
    if cursor < end:
        gaps.append((cursor, end))
    return gaps
