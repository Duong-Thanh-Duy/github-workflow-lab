"""Validate and copy a small named adjacency-list graph."""


def graph_copy(graph):
    if not isinstance(graph, dict) or any(not isinstance(node, str) or not node for node in graph):
        raise ValueError("Graph keys must be nonempty node names")
    copied = {}
    for node, neighbors in graph.items():
        if not isinstance(neighbors, (list, tuple)):
            raise ValueError("Neighbors must be a list or tuple")
        if any(not isinstance(neighbor, str) or neighbor not in graph for neighbor in neighbors):
            raise ValueError("Unknown neighbor")
        copied[node] = list(dict.fromkeys(neighbors))
    return copied
