from exercises._contracts import finite_values

def exponential_smoothing(values, alpha):
    sequence = finite_values(values)
    finite_values([alpha])
    if not 0 <= alpha <= 1:
        raise ValueError("alpha must be between 0 and 1")
    if not sequence:
        return []
    smoothed = [sequence[0]]
    for value in sequence[1:]:
        smoothed.append(alpha * value + (1 - alpha) * smoothed[-1])
    return smoothed
