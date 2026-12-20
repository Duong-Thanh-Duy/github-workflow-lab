from exercises._contracts import integers

def shell_sort(values):
    ordered = integers(values)
    gap = len(ordered) // 2
    while gap:
        for position in range(gap, len(ordered)):
            value, cursor = ordered[position], position
            while cursor >= gap and ordered[cursor - gap] > value:
                ordered[cursor] = ordered[cursor - gap]
                cursor -= gap
            ordered[cursor] = value
        gap //= 2
    return ordered
