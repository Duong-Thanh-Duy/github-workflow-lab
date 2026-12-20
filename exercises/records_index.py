from exercises._records import records_copy, field_name

def index_records(records, field):
    field_name(field)
    indexed = {}
    for record in records_copy(records):
        if field not in record:
            raise ValueError("Index field is missing")
        try:
            key = record[field]
            if key in indexed:
                raise ValueError("Duplicate record key")
            indexed[key] = record
        except TypeError as error:
            raise ValueError("Index values must be hashable") from error
    return indexed
