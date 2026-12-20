from collections import deque
from exercises._contracts import integers, integer

def sliding_maximum(values, window):
    sequence = integers(values)
    integer(window, 1)
    candidates, maxima = deque(), []
    for position, value in enumerate(sequence):
        while candidates and candidates[0] <= position - window:
            candidates.popleft()
        while candidates and sequence[candidates[-1]] <= value:
            candidates.pop()
        candidates.append(position)
        if position + 1 >= window:
            maxima.append(sequence[candidates[0]])
    return maxima
