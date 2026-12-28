from datetime import datetime as dt
import pytest
from booking.models import Table
from booking.schedule import Schedule

D = lambda h, m=0: dt(2026, 12, 29, h, m)


@pytest.fixture
def s():
    s = Schedule([Table(1, 2), Table(4, 4), Table(8, 8)])
    s.add(4, D(18), D(20))
    return s


def test_free_table(s):
    assert s.is_free(1, D(18), D(20))


@pytest.mark.parametrize("h,m,ok", [(19, 30, False), (20, 0, False), (20, 15, True), (20, 30, True), (16, 0, False), (15, 45, True)])
def test_boundaries(s, h, m, ok):
    start = D(h, m)
    assert s.is_free(4, start, start.replace(hour=start.hour + 2)) is ok


def test_pick_smallest_table(s):
    assert s.pick_table(3, D(12)).number == 4


def test_pick_skips_busy(s):
    assert s.pick_table(3, D(18)).number == 8


def test_add_busy_raises(s):
    with pytest.raises(ValueError):
        s.add(4, D(19), D(21))


def test_free_slots(s):
    slots = s.free_slots(6, D(10), D(23))
    assert slots[0] == "10:00" and slots[-1] == "21:00"
