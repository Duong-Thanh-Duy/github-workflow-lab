from datetime import timedelta
from exercises._contracts import integer
from exercises._dates import iso_date

def next_weekday(value, weekday, include_today=False):
    day = iso_date(value)
    integer(weekday, 0)
    if weekday > 6 or type(include_today) is not bool:
        raise ValueError("Invalid weekday or inclusion setting")
    distance = (weekday - day.weekday()) % 7
    if distance == 0 and not include_today:
        distance = 7
    try:
        return (day + timedelta(days=distance)).isoformat()
    except OverflowError as error:
        raise ValueError("Next weekday outside date range") from error
