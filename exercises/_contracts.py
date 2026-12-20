"""Shared boundary checks for pure practice functions."""

import math


def integer(value, minimum=None):
    if type(value) is not int or (minimum is not None and value < minimum):
        raise ValueError("Expected an integer within the allowed range")
    return value


def integers(values):
    try:
        sequence = list(values)
    except TypeError as error:
        raise ValueError("Expected an iterable of integers") from error
    if any(type(value) is not int for value in sequence):
        raise ValueError("Expected integer values, excluding booleans")
    return sequence


def text(value):
    if not isinstance(value, str):
        raise ValueError("Expected text")
    return value


def finite_values(values):
    try:
        sequence = list(values)
    except TypeError as error:
        raise ValueError("Expected numeric values") from error
    for value in sequence:
        if isinstance(value, bool) or not isinstance(value, (int, float)):
            raise ValueError("Expected finite numeric values")
        if not -1e100 <= value <= 1e100 or not math.isfinite(value):
            raise ValueError("Numeric magnitude must not exceed 1e100")
    return sequence
