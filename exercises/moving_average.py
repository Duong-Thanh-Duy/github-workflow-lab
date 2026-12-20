"""Compute trailing means for complete windows with bounded extra storage."""

from collections import deque
import math


def moving_average(values, window):
    if type(window) is not int or window < 1:
        raise ValueError("window must be a positive integer")
    recent = deque()
    averages = []
    for value in values:
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ValueError("Samples must be finite numbers")
        try:
            sample = float(value)
        except OverflowError as error:
            raise ValueError("Sample is too large") from error
        if not math.isfinite(sample):
            raise ValueError("Samples must be finite numbers")
        recent.append(sample)
        if len(recent) > window:
            recent.popleft()
        if len(recent) == window:
            # Scale first to avoid overflowing a sum of large finite samples.
            averages.append(math.fsum(sample / window for sample in recent))
    return averages
