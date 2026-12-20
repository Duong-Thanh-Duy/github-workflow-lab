from collections import deque
from exercises._graphs import graph_copy

def bfs_path(graph, start, end):
    graph = graph_copy(graph)
    if not isinstance(start, str) or not isinstance(end, str) or start not in graph or end not in graph:
        raise ValueError("Unknown start or end")
    parents, queue = {start: None}, deque([start])
    while queue:
        node = queue.popleft()
        if node == end:
            path = []
            while node is not None:
                path.append(node); node = parents[node]
            return path[::-1]
        for neighbor in graph[node]:
            if neighbor not in parents:
                parents[neighbor] = node
                queue.append(neighbor)
    return None
