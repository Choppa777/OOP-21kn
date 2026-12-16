"""Тести до задачі 11.8."""

import pytest

from task_11_8 import FakeNotifier, InMemoryRepository, Order, OrderService


@pytest.fixture
def fakes():
    return InMemoryRepository(), FakeNotifier()


def test_order_is_saved(fakes):
    repository, notifier = fakes
    order = Order(1, "ivan@mail.com", 100)

    OrderService(repository, notifier).place(order)

    assert repository.orders == [order]


def test_customer_is_notified(fakes):
    repository, notifier = fakes

    OrderService(repository, notifier).place(Order(1, "a@b.com", 100))

    assert notifier.messages == [("a@b.com", "Order #1 accepted.")]


def test_incorrect_order_is_not_saved(fakes):
    repository, notifier = fakes

    with pytest.raises(ValueError):
        OrderService(repository, notifier).place(Order(1, "a@b.com", 0))

    assert repository.orders == notifier.messages == []
