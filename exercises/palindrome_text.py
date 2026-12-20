import unicodedata
from exercises._contracts import text

def palindrome_text(value):
    normalized = unicodedata.normalize("NFC", text(value)).casefold()
    filtered = "".join(character for character in normalized if character.isalnum())
    return filtered == filtered[::-1]
