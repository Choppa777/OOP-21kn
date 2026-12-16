"""Тести для Money (тема 04)."""

import pytest

from money import Money


def test_sum_of_list():
    assert sum([Money(100), Money(250)]) == Money(350)


def test_subtract_multiply_and_compare():
    assert Money(300) - Money(100) == Money(200)
    assert Money(100) * 3 == Money(300)
    assert Money(100) < Money(200)


def test_bool():
    assert Money(1)
    assert not Money(0)


def test_different_currencies_fail():
    with pytest.raises(ValueError):
        Money(1, "UAH") + Money(1, "USD")
