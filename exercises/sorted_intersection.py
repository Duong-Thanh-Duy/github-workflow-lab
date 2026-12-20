from exercises._contracts import integers

def sorted_intersection(first, second):
    first, second = integers(first), integers(second)
    if any(a > b for seq in (first, second) for a, b in zip(seq, seq[1:])):
        raise ValueError("Inputs must be ascending")
    common, left, right = [], 0, 0
    while left < len(first) and right < len(second):
        if first[left] < second[right]:
            left += 1
        elif first[left] > second[right]:
            right += 1
        else:
            if not common or common[-1] != first[left]:
                common.append(first[left])
            left += 1; right += 1
    return common
