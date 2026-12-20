from exercises._time_intervals import time_intervals

def interval_intersection(first, second):
    first, second = time_intervals(first), time_intervals(second)
    if any(a[1] > b[0] for sequence in (first, second) for a, b in zip(sequence, sequence[1:])):
        raise ValueError("Each collection must be internally disjoint")
    overlaps, left, right = [], 0, 0
    while left < len(first) and right < len(second):
        start, end = max(first[left][0], second[right][0]), min(first[left][1], second[right][1])
        if start < end:
            overlaps.append((start, end))
        if first[left][1] <= second[right][1]:
            left += 1
        else:
            right += 1
    return overlaps
