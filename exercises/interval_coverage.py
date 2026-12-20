from exercises._time_intervals import time_intervals

def interval_coverage(intervals):
    covered, cursor = 0, None
    for start, end in time_intervals(intervals):
        if cursor is None or start > cursor:
            covered += end - start
        elif end > cursor:
            covered += end - cursor
        cursor = end if cursor is None else max(cursor, end)
    return covered
