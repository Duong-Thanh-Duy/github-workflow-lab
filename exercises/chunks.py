"""Split an iterable lazily into fresh lists of a bounded size."""

from itertools import islice


def chunks(items, size):
    if type(size) is not int or size < 1:
        raise ValueError("size must be a positive integer")
    iterator = iter(items)

    def generate():
        while batch := list(islice(iterator, size)):
            yield batch

    return generate()
