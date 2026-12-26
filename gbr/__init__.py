"""Domain-neutral resolution of a goal over mandatory dependencies."""
from graphlib import TopologicalSorter

def resolve(goal, graph, observations, weights=None):
    needed = set()
    def visit(node):
        if node not in needed:
            needed.add(node)
            for child in graph.get(node, []):
                visit(child)
    visit(goal)
    leaves = needed.difference(graph)
    if not leaves:
        raise ValueError("No requirements")
    status = {}
    for node in TopologicalSorter(graph).static_order():
        if node not in needed:
            continue
        if node in leaves:
            status[node] = observations.get(node, "open")
        else:
            states = [status[x] for x in graph[node]]
            if not states:
                raise ValueError("Empty dependency list")
            status[node] = ("supported" if all(x == "supported" for x in states)
                            else "conflict" if "conflict" in states else "open")
    w = {k:(weights or {}).get(k,1) for k in sorted(leaves)}
    if min(w.values()) <= 0:
        raise ValueError("Weights must be positive")
    gaps = [k for k in w if status[k] != "supported"]
    return dict(status=status, gaps=gaps, gap=sum(w[k] for k in gaps)/sum(w.values()))

def affected(graph, changed):
    result = set(changed)
    for node in TopologicalSorter(graph).static_order():
        if result.intersection(graph.get(node, [])):
            result.add(node)
    return sorted(result)
