import heapq
from exercises._contracts import integers

def heap_sort(values):
    heap = integers(values)
    heapq.heapify(heap)
    return [heapq.heappop(heap) for _ in range(len(heap))]
