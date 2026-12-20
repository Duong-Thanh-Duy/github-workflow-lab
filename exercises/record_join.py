"""Left join dictionaries against unique, non-null right-hand keys."""


def left_join(left, right, key):
    if not isinstance(key, str) or not key:
        raise ValueError("key must be a nonempty string")
    index = {}
    for record in right:
        if not isinstance(record, dict) or key not in record or record[key] is None:
            raise ValueError("Right records require a non-null join key")
        identifier = record[key]
        try:
            if identifier in index:
                raise ValueError("Duplicate right-hand join key")
            index[identifier] = record
        except TypeError as error:
            raise ValueError("Join keys must be hashable") from error
    joined = []
    for record in left:
        if not isinstance(record, dict) or key not in record or record[key] is None:
            raise ValueError("Left records require a non-null join key")
        try:
            match = index.get(record[key])
        except TypeError as error:
            raise ValueError("Join keys must be hashable") from error
        joined.append((record.copy(), None if match is None else match.copy()))
    return joined
