"""Count normalized words while keeping apostrophes inside words."""

from collections import Counter
import re
import unicodedata


def word_frequencies(text):
    if not isinstance(text, str):
        raise ValueError("text must be a string")
    normalized = unicodedata.normalize("NFC", text).casefold().replace("’", "'")
    words = re.findall(r"[^\W_]+(?:'[^\W_]+)*", normalized, flags=re.UNICODE)
    return dict(Counter(words))
