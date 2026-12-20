from exercises._graphs import graph_copy

def task_layers(prerequisites):
    prerequisites = graph_copy(prerequisites)
    remaining = {task: len(parents) for task, parents in prerequisites.items()}
    children = {task: [] for task in prerequisites}
    for task, parents in prerequisites.items():
        for parent in parents:
            children[parent].append(task)
    ready = sorted(task for task, count in remaining.items() if count == 0)
    layers, visited = [], 0
    while ready:
        layers.append(ready); visited += len(ready)
        following = []
        for task in ready:
            for child in children[task]:
                remaining[child] -= 1
                if remaining[child] == 0:
                    following.append(child)
        ready = sorted(following)
    if visited != len(prerequisites):
        raise ValueError("Task dependencies contain a cycle")
    return layers
