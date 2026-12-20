from exercises._contracts import integers, integer

def range_sums(values, queries):
    sequence = integers(values)
    prefix = [0]
    for value in sequence:
        prefix.append(prefix[-1] + value)
    totals = []
    for start, end in queries:
        integer(start, 0); integer(end, 0)
        if start > end or end > len(sequence):
            raise ValueError("Invalid half-open range")
        totals.append(prefix[end] - prefix[start])
    return totals
