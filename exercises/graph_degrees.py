from exercises._graphs import graph_copy

def graph_degrees(graph):
    graph = graph_copy(graph)
    incoming = {node: 0 for node in graph}
    for neighbors in graph.values():
        for neighbor in neighbors:
            incoming[neighbor] += 1
    return {node: (incoming[node], len(neighbors)) for node, neighbors in graph.items()}
