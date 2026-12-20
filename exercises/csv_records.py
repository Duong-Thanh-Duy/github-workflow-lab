"""Read a small CSV document with unique headers and consistent row width."""

import csv
from io import StringIO


def parse_csv_records(document):
    if not isinstance(document, str):
        raise ValueError("CSV document must be text")
    reader = csv.reader(StringIO(document.removeprefix("\ufeff"), newline=""), strict=True)
    try:
        headers = next(reader, None)
        if headers is None:
            return []
        if not headers or any(not header.strip() for header in headers) or len(set(headers)) != len(headers):
            raise ValueError("CSV headers must be nonempty and unique")
        records = []
        for row in reader:
            if not row:
                continue
            if len(row) != len(headers):
                raise ValueError(f"CSV row ending on line {reader.line_num} has the wrong field count")
            records.append(dict(zip(headers, row)))
        return records
    except csv.Error as error:
        raise ValueError(f"Invalid CSV: {error}") from error
