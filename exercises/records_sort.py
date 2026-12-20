from exercises._records import records_copy, field_name

def sort_records(records, field, reverse=False):
    field_name(field)
    if type(reverse) is not bool:
        raise ValueError("reverse must be boolean")
    copied = records_copy(records)
    if any(field not in record for record in copied):
        raise ValueError("Sort field is missing")
    try:
        return sorted(copied, key=lambda record: record[field], reverse=reverse)
    except TypeError as error:
        raise ValueError("Sort values are not comparable") from error
