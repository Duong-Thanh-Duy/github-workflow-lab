"""Flatten nested lists iteratively, detecting active-path cycles."""


def flatten_lists(nested):
    if not isinstance(nested, list):
        raise ValueError("Root must be a list")
    flattened = []
    active = {id(nested)}
    stack = [(iter(nested), id(nested))]
    while stack:
        iterator, identity = stack[-1]
        try:
            item = next(iterator)
        except StopIteration:
            stack.pop()
            active.remove(identity)
            continue
        if isinstance(item, list):
            if id(item) in active:
                raise ValueError("Nested list contains a cycle")
            active.add(id(item))
            stack.append((iter(item), id(item)))
        else:
            flattened.append(item)
    return flattened
