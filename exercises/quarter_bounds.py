import calendar
from datetime import date
from exercises._contracts import integer
from exercises._dates import iso_date

def quarter_bounds(value, fiscal_start_month=1):
    day = iso_date(value)
    integer(fiscal_start_month, 1)
    if fiscal_start_month > 12:
        raise ValueError("Fiscal start month exceeds 12")
    fiscal_year = day.year - (day.month < fiscal_start_month)
    quarter = ((day.month - fiscal_start_month) % 12) // 3
    absolute_month = fiscal_year * 12 + fiscal_start_month - 1 + quarter * 3
    start_year, start_month = divmod(absolute_month, 12)
    end_year, end_month = divmod(absolute_month + 2, 12)
    try:
        start = date(start_year, start_month + 1, 1)
        end = date(end_year, end_month + 1, calendar.monthrange(end_year, end_month + 1)[1])
    except (ValueError, OverflowError) as error:
        raise ValueError("Quarter outside date range") from error
    return start.isoformat(), end.isoformat()
