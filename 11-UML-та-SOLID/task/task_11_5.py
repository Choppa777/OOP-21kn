"""Задача 11.5 — Discount, EmployeeDiscount, price, RegularDiscount, StudentDiscount…"""

from abc import ABC, abstractmethod

import pytest


class Discount(ABC):
    """Strategy of a discount."""

    @property
    @abstractmethod
    def rate(self) -> float:
        """Part of the price that is subtracted."""

    def apply(self, amount: float) -> float:
        if amount < 0:
            raise ValueError("Amount can't be negative.")

        return amount * (1 - self.rate)


class EmployeeDiscount(Discount):
    """Employee of the shop."""

    @property
    def rate(self) -> float:
        return 0.3


def price(discount: Discount, amount: float) -> float:
    return discount.apply(amount)


class RegularDiscount(Discount):
    """Regular customer."""

    @property
    def rate(self) -> float:
        return 0


class StudentDiscount(Discount):
    """Student."""

    @property
    def rate(self) -> float:
        return 0.1


class VipDiscount(Discount):
    """VIP customer."""

    @property
    def rate(self) -> float:
        return 0.2


def demo() -> None:
    print("Демо відсутнє: поведінку див. у тестах нижче.")


# --- тести ---

@pytest.mark.parametrize("discount, expected", [
    (RegularDiscount(), 100), (VipDiscount(), 80),
    (StudentDiscount(), 90), (EmployeeDiscount(), 70),
])
def test_price(discount, expected):
    assert price(discount, 100) == expected


def test_new_discount_needs_no_changes():
    class HalfDiscount(Discount):
        rate = 0.5

    assert price(HalfDiscount(), 100) == 50


def test_negative_amount_fails():
    with pytest.raises(ValueError):
        price(VipDiscount(), -1)


if __name__ == "__main__":
    demo()
