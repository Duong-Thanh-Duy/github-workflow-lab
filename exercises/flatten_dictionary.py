def flatten_dictionary(mapping):
    if not isinstance(mapping, dict):
        raise ValueError("Expected a dictionary")
    flattened = {}
    def visit(current, path):
        if len(path) > 32:
            raise ValueError("Maximum nesting depth exceeded")
        for key, value in current.items():
            if not isinstance(key, str):
                raise ValueError("Dictionary keys must be strings")
            next_path = path + (key,)
            if len(next_path) > 32:
                raise ValueError("Maximum nesting depth exceeded")
            if isinstance(value, dict) and value:
                visit(value, next_path)
            else:
                flattened[next_path] = value
    visit(mapping, ())
    return flattened
