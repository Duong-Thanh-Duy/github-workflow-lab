"""Order named tasks using their prerequisites; reject cycles."""

from collections import deque


def order_tasks(prerequisites):
    tasks = list(prerequisites)
    if any(not isinstance(task, str) or not task for task in tasks):
        raise ValueError("Task names must be nonempty strings")
    following = {task: [] for task in tasks}
    remaining = {}
    for task, required in prerequisites.items():
        if isinstance(required, str):
            raise ValueError("Prerequisites must be a collection, not a string")
        unique = set(required)
        if any(name not in prerequisites for name in unique):
            raise ValueError("Unknown prerequisite")
        remaining[task] = len(unique)
        for name in unique:
            following[name].append(task)
    ready = deque(task for task in tasks if remaining[task] == 0)
    ordered = []
    while ready:
        task = ready.popleft()
        ordered.append(task)
        for child in following[task]:
            remaining[child] -= 1
            if remaining[child] == 0:
                ready.append(child)
    if len(ordered) != len(tasks):
        raise ValueError("Task dependencies contain a cycle")
    return ordered
