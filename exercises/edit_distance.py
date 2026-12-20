"""Compute unit-cost Levenshtein distance between two text strings."""


def edit_distance(first, second):
    if not isinstance(first, str) or not isinstance(second, str):
        raise ValueError("Both inputs must be strings")
    if len(first) < len(second):
        first, second = second, first
    previous = list(range(len(second) + 1))
    for row, character in enumerate(first, 1):
        current = [row]
        for column, other in enumerate(second, 1):
            current.append(min(current[-1] + 1, previous[column] + 1,
                               previous[column - 1] + (character != other)))
        previous = current
    return previous[-1]
