"""Расписание столов: проверка пересечений и поиск свободного времени."""
from bisect import bisect_left, insort
from datetime import datetime, timedelta

CLEANING = timedelta(minutes=15)
DURATION = timedelta(hours=2)
STEP = timedelta(minutes=30)


def overlaps(start_a, end_a, start_b, end_b):
    """Пересекаются ли две брони с учётом уборки стола после каждой."""
    return start_a < end_b + CLEANING and start_b < end_a + CLEANING


class Schedule:
    def __init__(self, tables):
        self.tables = {t.number: t for t in tables}
        self._busy = {t.number: [] for t in tables}  # отсортированные (start, end)

    def is_free(self, table, start, end):
        busy = self._busy[table]
        i = bisect_left(busy, (start, start))
        for j in (i - 1, i):  # достаточно проверить соседей
            if 0 <= j < len(busy) and overlaps(start, end, *busy[j]):
                return False
        return True

    def add(self, table, start, end):
        if not self.is_free(table, start, end):
            raise ValueError("Стол занят")
        insort(self._busy[table], (start, end))

    def pick_table(self, guests, start, end=None):
        end = end or start + DURATION
        fits = sorted((t for t in self.tables.values() if t.seats >= guests),
                      key=lambda t: (t.seats, t.number))
        for t in fits:
            if self.is_free(t.number, start, end):
                return t
        return None

    def free_slots(self, guests, day_open, day_close):
        slots, t = [], day_open
        while t + DURATION <= day_close:
            if self.pick_table(guests, t):
                slots.append(t.strftime("%H:%M"))
            t += STEP
        return slots


def is_free_naive(bookings, start, end):
    """Первая версия: перебор всех броней стола, O(n)."""
    return all(not overlaps(start, end, s, e) for s, e in bookings)
