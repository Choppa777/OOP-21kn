"""Тести для MathUtils (тема 02)."""

import pytest

from math_utils import MathUtils


def test_gcd():
    assert MathUtils.gcd(48, 18) == 6


@pytest.mark.parametrize("number, expected", [
    (1, False), (2, True), (9, False), (13, True),
])
def test_is_prime(number, expected):
    assert MathUtils.is_prime(number) == expected


def test_factorial():
    assert MathUtils.factorial(0) == 1
    assert MathUtils.factorial(5) == 120


def test_fibonacci():
    assert MathUtils.fibonacci(0) == 0
    assert MathUtils.fibonacci(10) == 55
