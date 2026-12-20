from exercises.records_index import index_records

def diff_records(before, after, field):
    old, new = index_records(before, field), index_records(after, field)
    return {
        "added": [record for key, record in new.items() if key not in old],
        "removed": [record for key, record in old.items() if key not in new],
        "changed": [(old[key], record) for key, record in new.items() if key in old and old[key] != record],
    }
