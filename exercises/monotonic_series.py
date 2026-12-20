from exercises._contracts import finite_values

def monotonic_series(values):
    sequence = finite_values(values)
    increased = any(left < right for left, right in zip(sequence, sequence[1:]))
    decreased = any(left > right for left, right in zip(sequence, sequence[1:]))
    if increased and decreased:
        return "unordered"
    return "increasing" if increased else "decreasing" if decreased else "constant"
