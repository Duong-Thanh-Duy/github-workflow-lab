from exercises._contracts import integer, text

def indent_block(value, spaces=4):
    text(value); integer(spaces, 0)
    if spaces > 256:
        raise ValueError("Indentation exceeds 256 spaces")
    prefix = " " * spaces
    return "".join(prefix + line for line in value.splitlines(keepends=True))
