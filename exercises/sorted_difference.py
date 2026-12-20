from exercises._contracts import integers

def sorted_difference(first, second):
    first, second = integers(first), integers(second)
    if any(a > b for seq in (first, second) for a, b in zip(seq, seq[1:])):
        raise ValueError("Inputs must be ascending")
    difference, right = [], 0
    for value in first:
        while right < len(second) and second[right] < value:
            right += 1
        if (right == len(second) or second[right] != value) and (not difference or difference[-1] != value):
            difference.append(value)
    return difference
