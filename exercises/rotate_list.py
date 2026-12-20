"""Return a new list rotated right by an arbitrary integer offset."""


def rotate_right(items, offset):
    if type(offset) is not int:
        raise ValueError("offset must be an integer")
    sequence = list(items)
    if not sequence:
        return []
    shift = offset % len(sequence)
    if shift == 0:
        return sequence
    return sequence[-shift:] + sequence[:-shift]
