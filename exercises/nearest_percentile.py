from exercises._contracts import finite_values, integer

def nearest_percentile(values, percentile):
    ordered = sorted(finite_values(values))
    integer(percentile, 0)
    if percentile > 100 or not ordered:
        raise ValueError("Need nonempty values and percentile at most 100")
    rank = max(1, (percentile * len(ordered) + 99) // 100)
    return ordered[rank - 1]
