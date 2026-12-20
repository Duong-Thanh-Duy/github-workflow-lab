from exercises._contracts import integer, text

def text_excerpt(value, limit):
    text(value); integer(limit, 1)
    normalized = " ".join(value.split())
    if len(normalized) <= limit:
        return normalized
    return normalized[:limit - 1].rstrip() + "…"
