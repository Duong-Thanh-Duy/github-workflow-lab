import calendar
from datetime import date
from exercises._dates import iso_date

def month_bounds(value):
    day = iso_date(value)
    last = calendar.monthrange(day.year, day.month)[1]
    return date(day.year, day.month, 1).isoformat(), date(day.year, day.month, last).isoformat()
