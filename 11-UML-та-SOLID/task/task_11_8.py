"""Задача 11.8 — Order, OrderRepository, Notifier, InMemoryRepository, FakeNotifier…"""

from abc import ABC, abstractmethod
from dataclasses import dataclass

import pytest


@dataclass(frozen=True)
class Order:
    """Order of a customer."""

    id: int
    email: str
    total: float


class OrderRepository(ABC):
    """Storage of orders."""

    @abstractmethod
    def save(self, order: Order):
        pass


class Notifier(ABC):
    """Sends messages to customers."""

    @abstractmethod
    def notify(self, email: str, message: str):
        pass


class InMemoryRepository(OrderRepository):
    """Keeps orders in memory."""

    def __init__(self):
        self.orders: list[Order] = []

    def save(self, order: Order):
        self.orders.append(order)


class FakeNotifier(Notifier):
    """Remembers messages."""

    def __init__(self):
        self.messages: list[tuple[str, str]] = []

    def notify(self, email: str, message: str):
        self.messages.append((email, message))


class OrderService:
    """Places orders using injected dependencies."""

    def __init__(self, repository: OrderRepository, notifier: Notifier):
        self._repository = repository
        self._notifier = notifier

    def place(self, order: Order):
        if order.total <= 0:
            raise ValueError("Total must be positive.")

        self._repository.save(order)
        self._notifier.notify(order.email, f"Order #{order.id} accepted.")


def demo() -> None:
    print("Демо відсутнє: поведінку див. у тестах нижче.")


# --- тести ---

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


if __name__ == "__main__":
    demo()
