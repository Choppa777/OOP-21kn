"""Тести для Polynomial (тема 04)."""

import pytest

from polynomial import Polynomial


def test_str_and_degree():
    polynomial = Polynomial([1, 0, 2])

    assert str(polynomial) == "1 + 2x^2"
    assert polynomial.degree == 2


def test_add_and_multiply():
    first = Polynomial([1, 1])
    second = Polynomial([-1, 1])

    assert first + second == Polynomial([0, 2])
    assert first * second == Polynomial([-1, 0, 1])


def test_call():
    assert Polynomial([1, 0, 2])(3) == 19


def test_empty_coefficients_fail():
    with pytest.raises(ValueError):
        Polynomial([])
