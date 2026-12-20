import unicodedata
from exercises._contracts import text

def anagram_groups(words):
    if not isinstance(words, (list, tuple)):
        raise ValueError("Expected a list or tuple")
    groups = {}
    for word in words:
        normalized = unicodedata.normalize("NFC", text(word)).casefold()
        key = tuple(sorted(normalized))
        groups.setdefault(key, []).append(word)
    return list(groups.values())
