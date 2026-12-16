"""Тести до задачі 12.1."""

import pytest

from task_12_1 import Order, OrderLine, Product


def test_subtotal():
    assert OrderLine(Product("Pen", 20), 3).subtotal() == 60


def test_total_with_discount():
    order = Order(10)
    order.add(Product("Pen", 20), 5)

    assert order.total() == 90


def test_empty_order():
    assert Order().total() == 0


def test_incorrect_discount_fails():
    with pytest.raises(ValueError):
        Order(101)
