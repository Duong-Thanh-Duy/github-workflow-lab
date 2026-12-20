from exercises._contracts import integers

def sorted_union(first, second):
    first, second = integers(first), integers(second)
    if any(a > b for seq in (first, second) for a, b in zip(seq, seq[1:])):
        raise ValueError("Inputs must be ascending")
    merged, left, right = [], 0, 0
    while left < len(first) or right < len(second):
        if right == len(second) or (left < len(first) and first[left] <= second[right]):
            value = first[left]; left += 1
        else:
            value = second[right]; right += 1
        if not merged or merged[-1] != value:
            merged.append(value)
    return merged
