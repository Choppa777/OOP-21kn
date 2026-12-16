"""Задача 10.4 — Countdown, Fibonacci."""


class Countdown:
    """Numbers from n to zero that can be iterated many times."""

    def __init__(self, n: int):
        """Create a countdown."""
        if n < 0:
            raise ValueError("Number can't be negative.")

        self.n = n

    def __iter__(self):
        """Start a new iteration."""
        yield from range(self.n, -1, -1)


class Fibonacci:
    """Iterator over the first n Fibonacci numbers."""

    def __init__(self, n: int):
        """Create an iterator."""
        if n < 0:
            raise ValueError("Number can't be negative.")

        self._left = n
        self._current = 0
        self._following = 1

    def __iter__(self) -> "Fibonacci":
        """Return itself, so it can be used only once."""
        return self

    def __next__(self) -> int:
        """Return the next number."""
        if self._left == 0:
            raise StopIteration

        self._left -= 1
        result = self._current
        self._current, self._following = (
            self._following, self._current + self._following)

        return result


def demo() -> None:
    # fibonacci numbers
    print('list(Fibonacci(7))', "->", list(Fibonacci(7)))

    # fibonacci is exhausted
    numbers = Fibonacci(3)
    list(numbers)
    print('list(numbers)', "->", list(numbers))

    # countdown can be repeated
    countdown = Countdown(2)
    print('list(countdown)', "->", list(countdown))
    print('list(countdown)', "->", list(countdown))


# --- тести ---

def test_fibonacci_numbers():
    assert list(Fibonacci(7)) == [0, 1, 1, 2, 3, 5, 8]


def test_fibonacci_is_exhausted():
    numbers = Fibonacci(3)

    list(numbers)

    assert list(numbers) == []


def test_countdown_can_be_repeated():
    countdown = Countdown(2)

    assert list(countdown) == [2, 1, 0]
    assert list(countdown) == [2, 1, 0]


if __name__ == "__main__":
    demo()
