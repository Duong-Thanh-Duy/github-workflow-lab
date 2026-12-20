from exercises._contracts import integers

def increasing_run(values):
    sequence = integers(values)
    if not sequence:
        return 0, 0
    start, best_start, best_end = 0, 0, 1
    for position in range(1, len(sequence)):
        if sequence[position] <= sequence[position - 1]:
            start = position
        if position + 1 - start > best_end - best_start:
            best_start, best_end = start, position + 1
    return best_start, best_end
