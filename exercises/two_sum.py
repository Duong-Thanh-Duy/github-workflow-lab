from exercises._contracts import integers, integer

def two_sum(values, target):
    sequence = integers(values)
    integer(target)
    seen = {}
    for position, value in enumerate(sequence):
        if target - value in seen:
            return seen[target - value], position
        seen.setdefault(value, position)
    return None
