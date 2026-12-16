"""Задача 1.3 — клас Counter."""


class Counter:
    """Лічильник, що не опускається нижче нуля."""

    def __init__(self) -> None:
        self._value = 0

    def increment(self) -> None:
        """Збільшує значення на 1."""
        self._value += 1

    def decrement(self) -> None:
        """Зменшує значення на 1, але не нижче 0."""
        if self._value > 0:
            self._value -= 1

    def reset(self) -> None:
        """Скидає лічильник до нуля."""
        self._value = 0

    def value(self) -> int:
        """Поточне значення."""
        return self._value

    def __repr__(self) -> str:
        return f"Counter({self._value})"


def demo() -> None:
    c1 = Counter()
    c2 = Counter()
    c1.increment()
    c1.increment()
    c1.decrement()
    print("c1:", c1.value())
    print("c2:", c2.value())
    c1.reset()
    print("c1 after reset:", c1.value())


# --- тести ---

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


if __name__ == "__main__":
    demo()
