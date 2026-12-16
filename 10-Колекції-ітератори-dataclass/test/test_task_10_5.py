"""Тести до задачі 10.5."""

from task_10_5 import chunks, primes, take, windows


def test_chunks():
    assert list(chunks([1, 2, 3, 4, 5], 2)) == [[1, 2], [3, 4], [5]]


def test_windows():
    assert list(windows([1, 2, 3], 2)) == [(1, 2), (2, 3)]
    assert list(windows([1], 2)) == []


def test_take_from_infinite_primes():
    assert list(take(primes(), 5)) == [2, 3, 5, 7, 11]


def test_generator_is_lazy():
    read = []
    source = (read.append(x) for x in range(10))

    result = chunks(source, 3)
    assert read == []

    next(result)
    assert read == [0, 1, 2]
