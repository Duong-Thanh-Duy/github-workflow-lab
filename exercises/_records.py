"""Copy small records with nonempty text field names."""


def records_copy(records):
    if not isinstance(records, (list, tuple)):
        raise ValueError("Records must be a list or tuple")
    copied = []
    for record in records:
        if not isinstance(record, dict) or any(not isinstance(key, str) or not key for key in record):
            raise ValueError("Each record requires nonempty text field names")
        copied.append(record.copy())
    return copied


def field_name(field):
    if not isinstance(field, str) or not field:
        raise ValueError("Field name must be nonempty text")
    return field
