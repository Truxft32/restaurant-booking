import pytest
from booking.menu_tree import count_dishes, table_combinations
from booking.hall_graph import build_graph, seat_group
from booking.models import Table

MENU = {"name": "Меню", "children": [
    {"name": "Горячее", "dishes": ["Лагман", "Плов", "Манты"], "children": [
        {"name": "Гриль", "dishes": ["Стейк", "Шашлык"]}]},
    {"name": "Напитки", "dishes": ["Чай", "Айран"]}]}


def test_count_dishes():
    assert count_dishes(MENU) == 7


def test_cycle_detected():
    a = {"name": "A", "children": []}
    a["children"].append(a)
    with pytest.raises(ValueError):
        count_dishes(a)


def test_combinations():
    t = [Table(1, 2), Table(2, 2), Table(3, 4)]
    combos = table_combinations(t, 6)
    assert all(sum(x.seats for x in c) >= 6 for c in combos)


def test_seat_group():
    g = build_graph([(1, 2), (2, 3), (3, 4), (5, 6)])
    seats = {1: 2, 2: 2, 3: 4, 4: 4, 5: 6, 6: 2}
    assert seat_group(g, seats, free={1, 2, 3, 4}, guests=10) == [2, 1, 3, 4] or \
        len(seat_group(g, seats, free={1, 2, 3, 4}, guests=10)) == 3
    assert seat_group(g, seats, free={5}, guests=6) == [5]
    assert seat_group(g, seats, free={1}, guests=6) is None
