"""Locate the first insertion point in an ascending random-access sequence."""


def lower_bound(items, target):
    left, right = 0, len(items)
    while left < right:
        middle = left + (right - left) // 2
        if items[middle] < target:
            left = middle + 1
        else:
            right = middle
    return left
