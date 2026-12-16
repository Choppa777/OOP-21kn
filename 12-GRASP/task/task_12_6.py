"""Задача 12.6 — Ticket, Adult, Child, Group, Senior…"""

from abc import ABC, abstractmethod

import pytest


class Ticket(ABC):
    """Polymorphism: every ticket type calculates its own price."""

    @abstractmethod
    def price(self, base: float) -> float:
        """Return price of the ticket."""


class Adult(Ticket):
    """Polymorphism: adult ticket costs full price."""

    def price(self, base: float) -> float:
        """Return price of the ticket."""
        return base * 1


class Child(Ticket):
    """Polymorphism: child ticket costs 50 % of the price."""

    def price(self, base: float) -> float:
        """Return price of the ticket."""
        return base * 0.5


class Group(Ticket):
    """Polymorphism: group ticket with a 10 % discount."""

    RATE = 0.9

    def __init__(self, size: int):
        """Create a ticket for several people."""
        if size <= 0:
            raise ValueError("Size must be positive.")

        self.size = size

    def price(self, base: float) -> float:
        """Return price for the whole group."""
        return base * self.size * self.RATE


class Senior(Ticket):
    """Polymorphism: senior ticket costs 70 % of the price."""

    def price(self, base: float) -> float:
        """Return price of the ticket."""
        return base * 0.7


def total(tickets: list[Ticket], base: float) -> float:
    """Return price of all tickets."""
    return sum(ticket.price(base) for ticket in tickets)


def demo() -> None:
    # total
    print('total([Adult(), Child()], 100)', "->", total([Adult(), Child()], 100))

    # group works with total
    print('total([Group(10)], 100)', "->", total([Group(10)], 100))


# --- тести ---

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


if __name__ == "__main__":
    demo()
