from bisect import bisect_right
from exercises._contracts import finite_values

def interpolate(xs, ys, x, clamp=False):
    xs, ys = finite_values(xs), finite_values(ys)
    finite_values([x])
    if len(xs) < 2 or len(xs) != len(ys) or any(a >= b for a, b in zip(xs, xs[1:])) or type(clamp) is not bool:
        raise ValueError("Invalid interpolation points or clamp setting")
    if x < xs[0] or x > xs[-1]:
        if not clamp:
            raise ValueError("Interpolation point outside domain")
        return ys[0] if x < xs[0] else ys[-1]
    if x == xs[-1]:
        return ys[-1]
    left = bisect_right(xs, x) - 1
    fraction = (x - xs[left]) / (xs[left + 1] - xs[left])
    return ys[left] + (ys[left + 1] - ys[left]) * fraction
