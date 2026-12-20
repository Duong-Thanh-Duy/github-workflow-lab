"""Find an earliest maximum-sum nonempty contiguous integer subarray."""


def max_subarray(values):
    sequence = list(values)
    if not sequence or any(type(value) is not int for value in sequence):
        raise ValueError("A nonempty sequence of integers is required")
    best_sum = running = sequence[0]
    best_start = start = 0
    best_end = 1
    for position in range(1, len(sequence)):
        value = sequence[position]
        if running < 0:
            running, start = value, position
        else:
            running += value
        if running > best_sum:
            best_sum, best_start, best_end = running, start, position + 1
    return best_start, best_end, best_sum
