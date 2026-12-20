from exercises._dates import iso_date

def iso_date_info(value):
    day = iso_date(value)
    week = day.isocalendar()
    return day.year, day.month, day.day, day.weekday(), week.year, week.week
