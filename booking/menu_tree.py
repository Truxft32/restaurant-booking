"""Дерево категорий меню и рекурсивные обходы."""


def count_dishes(node, seen=None):
    """Число блюд в категории и всех вложенных подкатегориях."""
    seen = set() if seen is None else seen
    if id(node) in seen:
        raise ValueError(f"Цикл в дереве меню: {node['name']}")
    seen.add(id(node))
    total = len(node.get("dishes", []))
    for child in node.get("children", []):
        total += count_dishes(child, seen)
    return total


def print_tree(node, level=0):
    lines = ["  " * level + f"{node['name']} ({len(node.get('dishes', []))})"]
    for child in node.get("children", []):
        lines += print_tree(child, level + 1)
    return lines


def table_combinations(tables, guests, chosen=(), start=0):
    """Рекурсивный перебор: наборы столов, где хватает мест (с отсечением)."""
    seats = sum(t.seats for t in chosen)
    if seats >= guests:
        return [chosen]
    result = []
    for i in range(start, len(tables)):
        result += table_combinations(tables, guests, chosen + (tables[i],), i + 1)
    return result
