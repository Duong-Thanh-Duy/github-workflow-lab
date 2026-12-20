from exercises._contracts import integers

def zero_runs(values):
    sequence = integers(values)
    runs, start = [], None
    for position, value in enumerate(sequence):
        if value == 0 and start is None:
            start = position
        elif value != 0 and start is not None:
            runs.append((start, position)); start = None
    if start is not None:
        runs.append((start, len(sequence)))
    return runs
