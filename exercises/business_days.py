from datetime import timedelta
from exercises._dates import iso_date

def business_days(start, end, holidays=()):
    first, last = iso_date(start), iso_date(end)
    if not isinstance(holidays, (list, tuple)):
        raise ValueError("Holidays must be a list or tuple")
    excluded = {iso_date(value) for value in holidays}
    span = (last - first).days + 1
    if not 1 <= span <= 3660:
        raise ValueError("Reversed or excessive date range")
    days = [first + timedelta(days=offset) for offset in range(span)]
    return [day.isoformat() for day in days if day.weekday() < 5 and day not in excluded]
