"""Calculate capped retry delays without sleeping or invoking a service."""

import math


def retry_delays(attempts, initial=1.0, multiplier=2.0, cap=60.0):
    if type(attempts) is not int or not 0 <= attempts <= 10000:
        raise ValueError("attempts must be an integer from 0 to 10000")
    for name, value in [("initial", initial), ("multiplier", multiplier), ("cap", cap)]:
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ValueError(f"{name} must be a finite number")
        try:
            finite = math.isfinite(value)
        except OverflowError:
            finite = False
        if not finite:
            raise ValueError(f"{name} must be finite")
    if initial < 0 or cap < 0 or multiplier < 1:
        raise ValueError("Delays must be nonnegative and multiplier >= 1")
    delay = min(float(initial), float(cap))
    delays = []
    for _ in range(attempts):
        delays.append(delay)
        delay = min(delay * multiplier, cap)
    return delays
