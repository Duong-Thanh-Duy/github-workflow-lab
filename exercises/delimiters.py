"""Validate (), [], and {} nesting while treating other characters literally."""


def balanced_delimiters(text):
    if not isinstance(text, str):
        raise ValueError("text must be a string")
    openings = {"(": ")", "[": "]", "{": "}"}
    expected = []
    for character in text:
        if character in openings:
            expected.append(openings[character])
        elif character in ")]}":
            if not expected or expected.pop() != character:
                return False
    return not expected
