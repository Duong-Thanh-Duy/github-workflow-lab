from exercises._contracts import integers

def product_except_self(values):
    sequence = integers(values)
    products = [1] * len(sequence)
    prefix = 1
    for position, value in enumerate(sequence):
        products[position] = prefix
        prefix *= value
    suffix = 1
    for position in range(len(sequence) - 1, -1, -1):
        products[position] *= suffix
        suffix *= sequence[position]
    return products
