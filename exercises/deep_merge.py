import math

def _clone(value, depth=0):
    if depth > 32:
        raise ValueError("Maximum configuration depth exceeded")
    if isinstance(value, dict):
        if any(not isinstance(key, str) for key in value):
            raise ValueError("Configuration keys must be strings")
        return {key: _clone(child, depth + 1) for key, child in value.items()}
    if isinstance(value, list):
        return [_clone(child, depth + 1) for child in value]
    if value is None or isinstance(value, (str, bool, int)):
        return value
    if isinstance(value, float) and math.isfinite(value):
        return value
    raise ValueError("Expected JSON-like configuration values")

def deep_merge(left, right):
    if not isinstance(left, dict) or not isinstance(right, dict):
        raise ValueError("Both configurations must be dictionaries")
    left, right = _clone(left), _clone(right)
    for key, value in right.items():
        left[key] = deep_merge(left[key], value) if key in left and isinstance(left[key], dict) and isinstance(value, dict) else value
    return left
