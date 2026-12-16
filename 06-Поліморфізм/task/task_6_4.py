"""Задача 6.4 — PaymentMethod, Card, cheapest, Crypto, PayPal."""

from abc import ABC, abstractmethod

import pytest


class PaymentMethod(ABC):
    """Base payment method with a commission."""

    @abstractmethod
    def fee(self, amount: float) -> float:
        """Return commission for the amount."""

    def pay(self, amount: float) -> tuple[float, float]:
        """Return charged money and commission."""
        if amount <= 0:
            raise ValueError("Amount must be positive.")

        fee = round(self.fee(amount), 2)

        return round(amount + fee, 2), fee


class Card(PaymentMethod):
    """Bank card with 1.5 % commission."""

    RATE = 0.015

    def fee(self, amount: float) -> float:
        """Return card commission."""
        return amount * self.RATE


def cheapest(methods: list[PaymentMethod], amount: float) -> PaymentMethod:
    """Return the method with the lowest commission."""
    return min(methods, key=lambda method: method.pay(amount)[1])


class Crypto(PaymentMethod):
    """Cryptocurrency with 0.5 % commission."""

    RATE = 0.005

    def fee(self, amount: float) -> float:
        """Return crypto commission."""
        return amount * self.RATE


class PayPal(PaymentMethod):
    """PayPal with 3 % and 5 UAH commission."""

    RATE = 0.03
    FIXED_FEE = 5

    def fee(self, amount: float) -> float:
        """Return PayPal commission."""
        return amount * self.RATE + self.FIXED_FEE


def demo() -> None:
    # cheapest
    crypto = Crypto()
    print('cheapest([Card(), crypto, PayPal()], 100)', "->", cheapest([Card(), crypto, PayPal()], 100))


# --- тести ---

@pytest.mark.parametrize("method, fee", [
    (Card(), 15), (PayPal(), 35), (Crypto(), 5),
])
def test_pay(method, fee):
    assert method.pay(1000) == (1000 + fee, fee)


def test_cheapest():
    crypto = Crypto()

    assert cheapest([Card(), crypto, PayPal()], 100) is crypto


def test_incorrect_amount_fails():
    with pytest.raises(ValueError):
        Card().pay(0)


if __name__ == "__main__":
    demo()
