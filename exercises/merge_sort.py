from exercises._contracts import integers

def merge_sort(values):
    sequence = integers(values)
    def sort(part):
        if len(part) < 2:
            return part
        middle = len(part) // 2
        left, right = sort(part[:middle]), sort(part[middle:])
        merged, first, second = [], 0, 0
        while first < len(left) and second < len(right):
            if left[first] <= right[second]:
                merged.append(left[first]); first += 1
            else:
                merged.append(right[second]); second += 1
        return merged + left[first:] + right[second:]
    return sort(sequence)
