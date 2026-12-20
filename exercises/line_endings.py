from exercises._contracts import text

def normalize_line_endings(value, ending="\n"):
    text(value)
    if ending not in ("\n", "\r\n"):
        raise ValueError("Use LF or CRLF")
    return value.replace("\r\n", "\n").replace("\r", "\n").replace("\n", ending)
