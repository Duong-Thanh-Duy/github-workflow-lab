from exercises._records import records_copy, field_name

def partition_dictionary(mapping, keys):
    copied = records_copy([mapping])[0]
    if not isinstance(keys, (list, tuple)):
        raise ValueError("Keys must be a list or tuple")
    for key in keys:
        field_name(key)
    selected = set(keys)
    return ({key: value for key, value in copied.items() if key in selected},
            {key: value for key, value in copied.items() if key not in selected})
