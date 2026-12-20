from exercises._contracts import text

def run_length_encode(value):
    text(value)
    runs = []
    for character in value:
        if runs and runs[-1][0] == character:
            runs[-1] = (character, runs[-1][1] + 1)
        else:
            runs.append((character, 1))
    return runs
