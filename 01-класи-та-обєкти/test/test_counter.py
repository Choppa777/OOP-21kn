"""Тести для Counter (задача 1.3)."""

from counter import Counter


def test_starts_at_zero() -> None:
    assert Counter().value() == 0


def test_increment() -> None:
    c = Counter()
    c.increment()
    c.increment()
    c.increment()
    assert c.value() == 3


def test_decrement() -> None:
    c = Counter()
    c.increment()
    c.increment()
    c.decrement()
    assert c.value() == 1


def test_no_negative() -> None:
    c = Counter()
    c.decrement()
    c.decrement()
    assert c.value() == 0


def test_reset() -> None:
    c = Counter()
    c.increment()
    c.increment()
    c.reset()
    assert c.value() == 0


def test_reset_already_zero() -> None:
    c = Counter()
    c.reset()
    assert c.value() == 0


def test_independence() -> None:
    a = Counter()
    b = Counter()
    a.increment()
    assert a.value() == 1
    assert b.value() == 0


def test_many_operations() -> None:
    c = Counter()
    for _ in range(10):
        c.increment()
    for _ in range(3):
        c.decrement()
    assert c.value() == 7
