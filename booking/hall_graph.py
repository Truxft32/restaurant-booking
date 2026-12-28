"""Граф зала: какие столы стоят рядом и их можно сдвинуть."""
from collections import deque


def build_graph(pairs):
    graph = {}
    for a, b in pairs:
        graph.setdefault(a, set()).add(b)
        graph.setdefault(b, set()).add(a)
    return graph


def seat_group(graph, seats, free, guests):
    """Поиск в ширину: соседние свободные столы, где хватит мест для группы."""
    best = None
    for start in sorted(free):
        group, total = [start], seats[start]
        queue, visited = deque([start]), {start}
        while queue and total < guests:
            cur = queue.popleft()
            for nxt in sorted(graph.get(cur, ())):
                if nxt in free and nxt not in visited:
                    visited.add(nxt)
                    queue.append(nxt)
                    group.append(nxt)
                    total += seats[nxt]
                    if total >= guests:
                        break
        if total >= guests and (best is None or len(group) < len(best)):
            best = group
    return best
