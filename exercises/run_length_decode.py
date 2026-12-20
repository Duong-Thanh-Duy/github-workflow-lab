from exercises._contracts import integer, text

def run_length_decode(runs, max_length=1000000):
    integer(max_length, 0)
    if not isinstance(runs, (list, tuple)):
        raise ValueError("Runs must be a list or tuple")
    pieces, total = [], 0
    for run in runs:
        if not isinstance(run, (list, tuple)) or len(run) != 2:
            raise ValueError("Expected character/count pairs")
        character, count = run
        text(character); integer(count, 1)
        if len(character) != 1:
            raise ValueError("Expected one code point")
        total += count
        if total > max_length:
            raise ValueError("Decoded result exceeds limit")
        pieces.append(character * count)
    return "".join(pieces)
