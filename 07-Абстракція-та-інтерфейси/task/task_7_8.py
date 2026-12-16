"""Задача 7.8 — Countdown."""

from collections.abc import Sequence

import pytest


class Countdown(Sequence):
    """Numbers from n down to zero."""

    def __init__(self, n: int):
        if n < 0:
            raise ValueError("Number can't be negative.")

        self._numbers = range(n, -1, -1)

    def __len__(self) -> int:
        return len(self._numbers)

    def __getitem__(self, index):
        return self._numbers[index]


def demo() -> None:
    # iteration
    print('list(Countdown(3))', "->", list(Countdown(3)))

    # in index and count
    countdown = Countdown(3)
    print('countdown.index(2)', "->", countdown.index(2))
    print('countdown.count(5)', "->", countdown.count(5))


# --- тести ---

def test_cannot_create_sequence():
    with pytest.raises(TypeError):
        Sequence()


def test_iteration():
    assert list(Countdown(3)) == [3, 2, 1, 0]


def test_in_index_and_count():
    countdown = Countdown(3)

    assert 2 in countdown
    assert countdown.index(2) == 1
    assert countdown.count(5) == 0


def test_negative_number_fails():
    with pytest.raises(ValueError):
        Countdown(-1)


if __name__ == "__main__":
    demo()
