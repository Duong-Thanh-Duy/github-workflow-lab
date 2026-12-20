"""Merge closed integer intervals without modifying the caller's collection."""


def merge_intervals(intervals):
    ordered = []
    for start, end in intervals:
        if type(start) is not int or type(end) is not int:
            raise ValueError("Interval endpoints must be integers")
        if start > end:
            raise ValueError("Interval start must not exceed its end")
        ordered.append((start, end))
    ordered.sort()
    merged = []
    for start, end in ordered:
        if merged and start <= merged[-1][1]:
            merged[-1] = (merged[-1][0], max(merged[-1][1], end))
        else:
            merged.append((start, end))
    return merged
