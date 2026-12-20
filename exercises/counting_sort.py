from exercises._contracts import integers

def counting_sort(values):
    sequence = integers(values)
    if not sequence:
        return []
    low, high = min(sequence), max(sequence)
    if high - low > 100000:
        raise ValueError("Value range exceeds 100000")
    counts = [0] * (high - low + 1)
    for value in sequence:
        counts[value - low] += 1
    return [index + low for index, count in enumerate(counts) for _ in range(count)]
