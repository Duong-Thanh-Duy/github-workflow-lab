from exercises._records import records_copy, field_name

def rename_record_fields(records, mapping):
    if not isinstance(mapping, dict):
        raise ValueError("Rename mapping must be a dictionary")
    for old, new in mapping.items():
        field_name(old); field_name(new)
    renamed = []
    for record in records_copy(records):
        rewritten = {}
        for key, value in record.items():
            destination = mapping.get(key, key)
            if destination in rewritten:
                raise ValueError("Renamed fields collide")
            rewritten[destination] = value
        renamed.append(rewritten)
    return renamed
