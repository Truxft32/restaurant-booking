import random
from booking.algorithms import merge_sort, bubble_sort, binary_search, linear_search


def test_sorts_match_builtin():
    data = [random.randint(0, 1000) for _ in range(500)]
    assert merge_sort(data) == sorted(data) == bubble_sort(data)


def test_sort_empty_and_one():
    assert merge_sort([]) == [] and merge_sort([5]) == [5]


def test_search():
    data = list(range(0, 1000, 3))
    for x in (0, 3, 999, 4, -1):
        assert binary_search(data, x) == linear_search(data, x)
