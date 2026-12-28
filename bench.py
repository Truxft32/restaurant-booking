import random, timeit, json
from bisect import bisect_left
from datetime import datetime, timedelta
from booking.algorithms import bubble_sort, merge_sort, linear_search, binary_search
from booking.schedule import Schedule, is_free_naive
from booking.models import Table

random.seed(7)
R = {"sort": [], "search": [], "check": []}
for n in (500, 1000, 2000, 4000):
    data = [random.random() for _ in range(n)]
    row = [n]
    for f in (bubble_sort, merge_sort, sorted):
        row.append(min(timeit.repeat(lambda: f(data), number=1, repeat=3)) * 1000)
    R["sort"].append(row)
for n in (10_000, 100_000, 1_000_000):
    data = list(range(n)); qs = [random.randrange(n) for _ in range(200)]
    row = [n]
    for f in (linear_search, binary_search, bisect_left):
        row.append(min(timeit.repeat(lambda: [f(data, q) for q in qs], number=1, repeat=3)) / 200 * 1e6)
    R["search"].append(row)
base = datetime(2026, 1, 1)
for n in (100, 1000, 10_000, 50_000):
    busy = [(base + timedelta(hours=3 * i), base + timedelta(hours=3 * i + 2)) for i in range(n)]
    s = Schedule([Table(1, 4)]); s._busy[1] = busy
    q = [base + timedelta(hours=3 * random.randrange(n) + 1) for _ in range(100)]
    a = min(timeit.repeat(lambda: [is_free_naive(busy, x, x + timedelta(hours=2)) for x in q], number=1, repeat=3)) / 100 * 1e6
    b = min(timeit.repeat(lambda: [s.is_free(1, x, x + timedelta(hours=2)) for x in q], number=1, repeat=3)) / 100 * 1e6
    R["check"].append([n, a, b])
json.dump(R, open("bench.json", "w"))
for k, v in R.items():
    print(k); [print("  ", r[0], *[f"{x:.3f}" for x in r[1:]]) for r in v]
