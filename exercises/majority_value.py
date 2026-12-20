from exercises._contracts import integers

def majority_value(values):
    sequence = integers(values)
    candidate, balance = None, 0
    for value in sequence:
        if balance == 0:
            candidate = value
        balance += 1 if value == candidate else -1
    return candidate if sequence and sequence.count(candidate) > len(sequence) // 2 else None
