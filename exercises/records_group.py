from exercises._records import records_copy, field_name

def group_records(records, field):
    field_name(field)
    grouped = {}
    for record in records_copy(records):
        if field not in record:
            raise ValueError("Grouping field is missing")
        try:
            grouped.setdefault(record[field], []).append(record)
        except TypeError as error:
            raise ValueError("Grouping values must be hashable") from error
    return grouped
