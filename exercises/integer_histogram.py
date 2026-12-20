from bisect import bisect_right
from exercises._contracts import integers

def integer_histogram(values, edges):
    sequence, edges = integers(values), integers(edges)
    if len(edges) < 2 or any(left >= right for left, right in zip(edges, edges[1:])):
        raise ValueError("Histogram edges must strictly increase")
    counts = [0] * (len(edges) - 1)
    for value in sequence:
        if value < edges[0] or value > edges[-1]:
            raise ValueError("Value outside histogram bounds")
        index = min(bisect_right(edges, value) - 1, len(counts) - 1)
        counts[index] += 1
    return counts
