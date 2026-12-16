"""Тести до задачі 10.4."""

from task_10_4 import Countdown, Fibonacci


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
