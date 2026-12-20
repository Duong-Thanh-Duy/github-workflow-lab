import heapq
from fractions import Fraction
from exercises._contracts import integers

def running_medians(values):
    lower, upper, medians = [], [], []
    for value in integers(values):
        heapq.heappush(lower, -value)
        heapq.heappush(upper, -heapq.heappop(lower))
        if len(upper) > len(lower):
            heapq.heappush(lower, -heapq.heappop(upper))
        medians.append(Fraction(-lower[0] + upper[0], 2) if len(lower) == len(upper) else Fraction(-lower[0]))
    return medians
