from exercises._contracts import integers

def selection_sort(values):
    ordered = integers(values)
    for position in range(len(ordered)):
        smallest = position
        for candidate in range(position + 1, len(ordered)):
            if ordered[candidate] < ordered[smallest]:
                smallest = candidate
        ordered[position], ordered[smallest] = ordered[smallest], ordered[position]
    return ordered
