from exercises._contracts import integers

def insertion_sort(values):
    ordered = integers(values)
    for position in range(1, len(ordered)):
        value, cursor = ordered[position], position
        while cursor and ordered[cursor - 1] > value:
            ordered[cursor] = ordered[cursor - 1]
            cursor -= 1
        ordered[cursor] = value
    return ordered
