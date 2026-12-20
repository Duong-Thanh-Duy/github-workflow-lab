from exercises._contracts import integers

def prefix_sums(values):
    totals = [0]
    for value in integers(values):
        totals.append(totals[-1] + value)
    return totals
