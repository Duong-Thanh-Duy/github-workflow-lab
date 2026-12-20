from datetime import timedelta
from exercises._contracts import integer
from exercises._dates import iso_date

def week_start(value, first_weekday=0):
    day = iso_date(value)
    integer(first_weekday, 0)
    if first_weekday > 6:
        raise ValueError("Weekday must be 0 through 6")
    try:
        return (day - timedelta(days=(day.weekday() - first_weekday) % 7)).isoformat()
    except OverflowError as error:
        raise ValueError("Week start outside date range") from error
