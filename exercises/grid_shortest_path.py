from collections import deque
from exercises._contracts import integers, integer

def grid_shortest_path(grid, start, end):
    if not isinstance(grid, (list, tuple)) or not grid:
        raise ValueError("Expected a grid")
    grid = [integers(row) for row in grid]
    width = len(grid[0])
    if not width or any(len(row) != width or any(cell not in (0, 1) for cell in row) for row in grid):
        raise ValueError("Expected a rectangular binary grid")
    points = []
    for point in (start, end):
        if not isinstance(point, (list, tuple)) or len(point) != 2:
            raise ValueError("Expected a coordinate pair")
        row, column = point
        integer(row, 0); integer(column, 0)
        if row >= len(grid) or column >= width:
            raise ValueError("Coordinates outside grid")
        points.append((row, column))
    start, end = points
    if grid[start[0]][start[1]] or grid[end[0]][end[1]]:
        return None
    queue, parents = deque([start]), {start: None}
    while queue:
        point = queue.popleft()
        if point == end:
            path = []
            while point is not None:
                path.append(point); point = parents[point]
            return path[::-1]
        row, column = point
        for neighbor in ((row - 1, column), (row, column + 1), (row + 1, column), (row, column - 1)):
            nr, nc = neighbor
            if 0 <= nr < len(grid) and 0 <= nc < width and grid[nr][nc] == 0 and neighbor not in parents:
                parents[neighbor] = point; queue.append(neighbor)
    return None
