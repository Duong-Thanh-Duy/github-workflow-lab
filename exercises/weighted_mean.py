import math
from exercises._contracts import finite_values

def weighted_mean(values, weights):
    values, weights = finite_values(values), finite_values(weights)
    if not values or len(values) != len(weights) or any(weight < 0 for weight in weights):
        raise ValueError("Need equal nonempty values and nonnegative weights")
    total_weight = math.fsum(weights)
    if total_weight == 0:
        raise ValueError("Total weight must be positive")
    return math.fsum(value * weight for value, weight in zip(values, weights)) / total_weight
