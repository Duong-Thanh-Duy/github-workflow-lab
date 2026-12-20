import csv
from io import StringIO
from exercises._contracts import text

def write_csv(headers, rows, neutralize=True):
    if not isinstance(headers, (list, tuple)) or not headers or not isinstance(rows, (list, tuple)) or type(neutralize) is not bool:
        raise ValueError("Invalid headers, rows or formula setting")
    output = StringIO(newline="")
    writer = csv.writer(output, lineterminator="\n")
    for row in [headers, *rows]:
        if not isinstance(row, (list, tuple)) or len(row) != len(headers):
            raise ValueError("Inconsistent row width")
        cells = []
        for value in row:
            text(value)
            if neutralize and value.lstrip(" \t\r\n").startswith(("=", "+", "-", "@")):
                value = "'" + value
            cells.append(value)
        writer.writerow(cells)
    return output.getvalue()
