import heapq
from exercises._contracts import integer

def dijkstra_path(graph, start, end):
    if not isinstance(graph, dict) or any(not isinstance(node, str) or not node for node in graph):
        raise ValueError("Invalid graph nodes")
    copied = {}
    for node, edges in graph.items():
        if not isinstance(edges, (list, tuple)):
            raise ValueError("Edges must be pairs")
        copied[node] = []
        for edge in edges:
            if not isinstance(edge, (list, tuple)) or len(edge) != 2:
                raise ValueError("Expected destination/weight pairs")
            neighbor, weight = edge
            integer(weight, 0)
            if not isinstance(neighbor, str) or neighbor not in graph:
                raise ValueError("Unknown neighbor")
            copied[node].append((neighbor, weight))
    if not isinstance(start, str) or not isinstance(end, str) or start not in graph or end not in graph:
        raise ValueError("Unknown endpoint")
    distances, parents, pending = {start: 0}, {start: None}, [(0, start)]
    while pending:
        cost, node = heapq.heappop(pending)
        if cost != distances[node]:
            continue
        if node == end:
            path = []
            while node is not None:
                path.append(node); node = parents[node]
            return cost, path[::-1]
        for neighbor, weight in copied[node]:
            candidate = cost + weight
            if neighbor not in distances or candidate < distances[neighbor]:
                distances[neighbor] = candidate; parents[neighbor] = node
                heapq.heappush(pending, (candidate, neighbor))
    return None
