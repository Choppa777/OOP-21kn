"""Задача 10.5 — chunks, windows, take, primes."""

from collections import deque
from itertools import islice
from math import isqrt


def chunks(seq, n: int):
    """Split items into parts of size n."""
    if n <= 0:
        raise ValueError("Size must be positive.")

    iterator = iter(seq)

    while chunk := list(islice(iterator, n)):
        yield chunk


def windows(seq, k: int):
    """Yield sliding windows of size k."""
    if k <= 0:
        raise ValueError("Size must be positive.")

    window = deque(maxlen=k)

    for item in seq:
        window.append(item)

        if len(window) == k:
            yield tuple(window)


def take(iterable, n: int):
    """Yield the first n items."""
    yield from islice(iterable, n)


def primes():
    """Yield prime numbers forever."""
    number = 2

    while True:
        divisors = range(2, isqrt(number) + 1)

        if all(number % divisor for divisor in divisors):
            yield number

        number += 1


def demo() -> None:
    # chunks
    print('list(chunks([1, 2, 3, 4, 5], 2))', "->", list(chunks([1, 2, 3, 4, 5], 2)))

    # windows
    print('list(windows([1, 2, 3], 2))', "->", list(windows([1, 2, 3], 2)))
    print('list(windows([1], 2))', "->", list(windows([1], 2)))

    # take from infinite primes
    print('list(take(primes(), 5))', "->", list(take(primes(), 5)))


# --- тести ---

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


if __name__ == "__main__":
    demo()
