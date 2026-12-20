from exercises._contracts import text

def parse_boolean(value):
    normalized = text(value).strip().casefold()
    if normalized in {"true", "yes", "1", "on"}:
        return True
    if normalized in {"false", "no", "0", "off"}:
        return False
    raise ValueError("Unknown boolean spelling")
