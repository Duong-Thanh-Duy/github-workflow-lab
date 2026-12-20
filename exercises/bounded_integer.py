import re
from exercises._contracts import integer, text

def parse_integer(value, low=-(2 ** 63), high=2 ** 63 - 1):
    text(value); integer(low); integer(high)
    if low > high or not re.fullmatch(r"[+-]?[0-9]{1,1000}", value):
        raise ValueError("Invalid integer syntax or bounds")
    parsed = int(value)
    if not low <= parsed <= high:
        raise ValueError("Integer outside allowed range")
    return parsed
