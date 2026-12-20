"""Iterate bounded inclusive calendar dates without timestamp arithmetic."""

from datetime import date, timedelta


def inclusive_dates(start, end, max_days=3660):
    if type(start) is not date or type(end) is not date:
        raise ValueError("start and end must be date objects, not timestamps")
    if type(max_days) is not int or max_days < 1:
        raise ValueError("max_days must be a positive integer")
    span = (end - start).days + 1
    if span < 1:
        raise ValueError("start must be on or before end")
    if span > max_days:
        raise ValueError("Date range exceeds max_days")
    return [start + timedelta(days=offset) for offset in range(span)]
