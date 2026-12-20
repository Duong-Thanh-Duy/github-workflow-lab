"""Summarize unique integer values as sorted inclusive consecutive ranges."""


def consecutive_ranges(values):
    unique = set()
    for value in values:
        if type(value) is not int:
            raise ValueError("Values must be integers")
        unique.add(value)
    ordered = sorted(unique)
    ranges = []
    for value in ordered:
        if ranges and value == ranges[-1][1] + 1:
            ranges[-1] = (ranges[-1][0], value)
        else:
            ranges.append((value, value))
    return ranges
