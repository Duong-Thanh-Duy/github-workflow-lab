from exercises._contracts import text

def common_prefix(words):
    if not isinstance(words, (list, tuple)):
        raise ValueError("Expected a list or tuple of strings")
    for word in words:
        text(word)
    if not words:
        return ""
    shortest = min(words, key=len)
    for position, character in enumerate(shortest):
        if any(word[position] != character for word in words):
            return shortest[:position]
    return shortest
