from exercises._contracts import text

def unique_substring(value):
    text(value)
    last, start, best_start, best_length = {}, 0, 0, 0
    for position, character in enumerate(value):
        start = max(start, last.get(character, -1) + 1)
        last[character] = position
        if position + 1 - start > best_length:
            best_start, best_length = start, position + 1 - start
    return value[best_start:best_start + best_length]
