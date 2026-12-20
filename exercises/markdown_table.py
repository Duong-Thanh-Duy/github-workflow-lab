import html
from exercises._contracts import text

def markdown_table(headers, rows):
    if not isinstance(headers, (list, tuple)) or not headers or not isinstance(rows, (list, tuple)):
        raise ValueError("Expected nonempty headers and a row collection")
    def escape(value):
        return html.escape(text(value), quote=False).replace("\\", "\\\\").replace("|", "\\|").replace("\r\n", "\n").replace("\r", "\n").replace("\n", "<br>")
    def render(row):
        if not isinstance(row, (list, tuple)) or len(row) != len(headers):
            raise ValueError("Row width differs from headers")
        return "| " + " | ".join(escape(cell) for cell in row) + " |"
    return "\n".join([render(headers), "| " + " | ".join("---" for _ in headers) + " |"] + [render(row) for row in rows])
