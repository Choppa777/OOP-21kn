"""Тести до задачі 10.2."""

from dataclasses import FrozenInstanceError

import pytest

from task_10_2 import Money


def test_add_returns_new_object():
    money = Money(10)

    assert money.add(Money(5)) == Money(15)
    assert money == Money(10)


def test_money_is_hashable():
    prices = {Money(10): "pen"}

    assert prices[Money(10)] == "pen"
    assert len({Money(1), Money(1)}) == 1


def test_field_cannot_be_changed():
    with pytest.raises(FrozenInstanceError):
        Money(10).amount = 20


def test_negative_amount_fails():
    with pytest.raises(ValueError):
        Money(-1)
