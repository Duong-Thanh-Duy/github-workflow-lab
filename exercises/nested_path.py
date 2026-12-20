"""Read explicit dictionary/list paths without evaluating expressions."""

_MISSING = object()


def get_path(document, path, default=_MISSING):
    if isinstance(path, (str, bytes)):
        raise ValueError("path must be a sequence of string keys or integer indexes")
    current = document
    for segment in path:
        if not isinstance(segment, str) and type(segment) is not int:
            raise ValueError("Path segments must be string keys or integer indexes")
        if isinstance(current, dict) and isinstance(segment, str) and segment in current:
            current = current[segment]
        elif isinstance(current, list) and type(segment) is int and 0 <= segment < len(current):
            current = current[segment]
        elif default is not _MISSING:
            return default
        else:
            raise KeyError(f"Missing path segment: {segment}")
    return current
