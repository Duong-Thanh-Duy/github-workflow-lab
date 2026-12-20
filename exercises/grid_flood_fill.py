from exercises._contracts import integers, integer

def flood_fill(grid, start, replacement):
    if not isinstance(grid, (list, tuple)) or not grid:
        raise ValueError("Expected a nonempty grid")
    copied = [integers(row) for row in grid]
    width = len(copied[0])
    if not width or any(len(row) != width for row in copied):
        raise ValueError("Expected a nonempty rectangular grid")
    if not isinstance(start, (list, tuple)) or len(start) != 2:
        raise ValueError("Expected row/column coordinates")
    row, column = start
    integer(row, 0); integer(column, 0); integer(replacement)
    if row >= len(copied) or column >= width:
        raise ValueError("Coordinates outside grid")
    original = copied[row][column]
    if original == replacement:
        return copied
    stack = [(row, column)]; copied[row][column] = replacement
    while stack:
        row, column = stack.pop()
        for nr, nc in ((row - 1, column), (row, column + 1), (row + 1, column), (row, column - 1)):
            if 0 <= nr < len(copied) and 0 <= nc < width and copied[nr][nc] == original:
                copied[nr][nc] = replacement; stack.append((nr, nc))
    return copied
