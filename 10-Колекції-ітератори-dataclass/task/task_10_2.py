"""Задача 10.2 — Money."""

from dataclasses import dataclass, FrozenInstanceError

import pytest


@dataclass(frozen=True)
class Money:
    """Immutable amount of money."""

    amount: float
    currency: str = "UAH"

    def __post_init__(self):
        """Check the amount and the currency."""
        if self.amount < 0:
            raise ValueError("Amount can't be negative.")

        if not self.currency:
            raise ValueError("Currency can't be empty.")

    def add(self, other: "Money") -> "Money":
        """Return a new sum of money."""
        if self.currency != other.currency:
            raise ValueError("Currencies are different.")

        return Money(self.amount + other.amount, self.currency)


def demo() -> None:
    # add returns new object
    money = Money(10)
    print('money.add(Money(5))', "->", money.add(Money(5)))
    print('money', "->", money)

    # money is hashable
    prices = {Money(10): 'pen'}
    print('prices[Money(10)]', "->", prices[Money(10)])
    print('len({Money(1), Money(1)})', "->", len({Money(1), Money(1)}))


# --- тести ---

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


if __name__ == "__main__":
    demo()
