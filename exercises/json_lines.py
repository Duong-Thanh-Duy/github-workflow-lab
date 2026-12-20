"""Parse bounded JSON Lines records with strict object and key rules."""

import json


def _unique_object(pairs):
    record = {}
    for key, value in pairs:
        if key in record:
            raise ValueError(f"Duplicate JSON key: {key}")
        record[key] = value
    return record


def _reject_constant(constant):
    raise ValueError(f"Nonfinite JSON number: {constant}")


def parse_json_lines(document, max_records=10000):
    if not isinstance(document, str):
        raise ValueError("document must be text")
    if type(max_records) is not int or max_records < 1:
        raise ValueError("max_records must be a positive integer")
    records = []
    for line_number, line in enumerate(document.splitlines(), 1):
        if not line.strip():
            continue
        if len(records) == max_records:
            raise ValueError("Record limit exceeded")
        try:
            record = json.loads(line, object_pairs_hook=_unique_object, parse_constant=_reject_constant)
            if not isinstance(record, dict):
                raise ValueError("Each record must be a JSON object")
        except (ValueError, RecursionError) as error:
            raise ValueError(f"Invalid JSON record on line {line_number}: {error}") from error
        records.append(record)
    return records
