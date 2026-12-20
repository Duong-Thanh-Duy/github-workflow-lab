from exercises._contracts import integers

def radix_sort(values):
    ordered = integers(values)
    if any(value < 0 for value in ordered):
        raise ValueError("Radix exercise accepts nonnegative integers")
    maximum = max(ordered, default=0)
    place = 1
    while maximum // place:
        buckets = [[] for _ in range(10)]
        for value in ordered:
            buckets[(value // place) % 10].append(value)
        ordered = [value for bucket in buckets for value in bucket]
        place *= 10
    return ordered
