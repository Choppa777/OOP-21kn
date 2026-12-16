"""Тести до задачі 12.6."""

import pytest

from task_12_6 import Adult, Child, Group, Senior, total


@pytest.mark.parametrize("ticket, expected", [
    (Adult(), 100), (Child(), 50), (Senior(), 70),
])
def test_price(ticket, expected):
    assert ticket.price(100) == expected


def test_total():
    assert total([Adult(), Child()], 100) == 150


def test_group_works_with_total():
    assert total([Group(10)], 100) == 900


def test_incorrect_group_fails():
    with pytest.raises(ValueError):
        Group(0)
