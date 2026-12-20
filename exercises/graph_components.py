from exercises._graphs import graph_copy

def graph_components(graph):
    graph = graph_copy(graph)
    neighbors = {node: set(adjacent) for node, adjacent in graph.items()}
    for node, adjacent in graph.items():
        for neighbor in adjacent:
            neighbors[neighbor].add(node)
    seen, groups = set(), []
    for root in sorted(graph):
        if root in seen:
            continue
        seen.add(root); stack = [root]; group = []
        while stack:
            node = stack.pop(); group.append(node)
            for neighbor in neighbors[node]:
                if neighbor not in seen:
                    seen.add(neighbor); stack.append(neighbor)
        groups.append(sorted(group))
    return groups
