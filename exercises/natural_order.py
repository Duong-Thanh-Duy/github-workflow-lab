"""Sort text labels by alternating casefolded text and ASCII digit runs."""

import re


def natural_order(labels):
    validated = list(labels)
    if any(not isinstance(label, str) for label in validated):
        raise ValueError("Labels must be strings")

    def key(label):
        tokens = []
        for token in re.split(r"([0-9]+)", label.casefold()):
            if token.isascii() and token.isdecimal():
                digits = token.lstrip("0") or "0"
                tokens.append((1, len(digits), digits))
            else:
                tokens.append((0, token))
        return tokens

    return sorted(validated, key=key)
