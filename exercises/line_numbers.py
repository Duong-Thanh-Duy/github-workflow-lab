from exercises._contracts import integer, text

def number_lines(value, start=1):
    text(value); integer(start, 0)
    lines = value.splitlines()
    width = len(str(start + len(lines) - 1)) if lines else 1
    return "\n".join(f"{number:>{width}}: {line}" for number, line in enumerate(lines, start))
