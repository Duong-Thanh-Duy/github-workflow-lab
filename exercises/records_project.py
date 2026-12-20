from exercises._records import records_copy, field_name

def project_records(records, fields):
    if not isinstance(fields, (list, tuple)):
        raise ValueError("Fields must be a list or tuple")
    for field in fields:
        field_name(field)
    if len(set(fields)) != len(fields):
        raise ValueError("Projection fields must be unique")
    projected = []
    for record in records_copy(records):
        if any(field not in record for field in fields):
            raise ValueError("Projection field is missing")
        projected.append({field: record[field] for field in fields})
    return projected
