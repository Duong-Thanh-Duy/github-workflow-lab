"""Keep the first dictionary for each hashable field value, preserving order."""


def unique_records(records, field):
    if not isinstance(field, str) or not field:
        raise ValueError("field must be a nonempty string")
    seen = set()
    unique = []
    for record in records:
        if not isinstance(record, dict) or field not in record:
            raise ValueError("Every record must contain the requested field")
        try:
            identifier = record[field]
            if identifier in seen:
                continue
            seen.add(identifier)
        except TypeError as error:
            raise ValueError("Record identifiers must be hashable") from error
        unique.append(record.copy())
    return unique
