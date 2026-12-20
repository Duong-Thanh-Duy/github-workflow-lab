from exercises._contracts import integers

def quick_sort(values):
    ordered = integers(values)
    stack = [(0, len(ordered) - 1)]
    while stack:
        low, high = stack.pop()
        if low >= high:
            continue
        pivot = ordered[(low + high) // 2]
        left, right = low, high
        while left <= right:
            while ordered[left] < pivot:
                left += 1
            while ordered[right] > pivot:
                right -= 1
            if left <= right:
                ordered[left], ordered[right] = ordered[right], ordered[left]
                left += 1; right -= 1
        if low < right:
            stack.append((low, right))
        if left < high:
            stack.append((left, high))
    return ordered
