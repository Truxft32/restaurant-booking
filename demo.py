from datetime import datetime as dt
from booking.models import Table
from booking.schedule import Schedule
from booking.menu_tree import print_tree, count_dishes
from booking.hall_graph import build_graph, seat_group
from booking.safe_log import get_logger

log = get_logger()
s = Schedule([Table(1, 2), Table(2, 2), Table(3, 2), Table(4, 4), Table(5, 4), Table(6, 4), Table(7, 6), Table(8, 8)])
s.add(4, dt(2026, 12, 29, 18), dt(2026, 12, 29, 20))
s.add(7, dt(2026, 12, 29, 19), dt(2026, 12, 29, 21))
s.add(8, dt(2026, 12, 29, 21), dt(2026, 12, 29, 23))
log.info("Новая бронь: стол %s, гость Айгерим, тел. %s", 4, "+77001234567")
print("Свободное время для 6 гостей:", ", ".join(s.free_slots(6, dt(2026, 12, 29, 17), dt(2026, 12, 29, 23))))
t = s.pick_table(3, dt(2026, 12, 29, 18, 30))
print("Стол для 3 гостей на 18:30:", t.number, f"({t.seats} места)")
menu = {"name": "Меню", "children": [
    {"name": "Горячее", "dishes": ["Лагман", "Плов", "Манты"], "children": [{"name": "Гриль", "dishes": ["Стейк", "Шашлык"]}]},
    {"name": "Напитки", "dishes": ["Чай", "Айран"]}]}
print("\n".join(print_tree(menu)))
print("Всего блюд:", count_dishes(menu))
g = build_graph([(1, 2), (2, 3), (4, 5), (5, 6), (3, 6)])
seats = {1: 2, 2: 2, 3: 2, 4: 4, 5: 4, 6: 4}
print("Группа из 10 гостей, сдвинуть столы:", seat_group(g, seats, free={1, 2, 3, 5, 6}, guests=10))
