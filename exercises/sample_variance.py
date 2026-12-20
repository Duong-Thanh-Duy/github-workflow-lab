import math
from exercises._contracts import finite_values

def sample_variance(values):
    sequence = finite_values(values)
    if len(sequence) < 2:
        raise ValueError("Sample variance needs at least two values")
    mean = math.fsum(sequence) / len(sequence)
    return math.fsum((value - mean) ** 2 for value in sequence) / (len(sequence) - 1)
