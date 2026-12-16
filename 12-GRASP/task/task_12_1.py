"""Задача 12.1 — Product, OrderLine, Order."""

from dataclasses import dataclass

import pytest


@dataclass(frozen=True)
class Product:
    """Information Expert: knows its own name and price."""

    name: str
    price: float


class OrderLine:
    """Information Expert: has product and qty, so counts subtotal."""

    def __init__(self, product: Product, qty: int):
        """Create a line."""
        if qty <= 0:
            raise ValueError("Quantity must be positive.")

        self._product = product
        self._qty = qty

    def subtotal(self) -> float:
        """Return price of the line."""
        return self._product.price * self._qty


class Order:
    """Information Expert: has all lines, so counts the total."""

    def __init__(self, discount_pct: float = 0):
        """Create an order with a discount in percents."""
        if not 0 <= discount_pct <= 100:
            raise ValueError("Discount must be between 0 and 100.")

        self._discount_pct = discount_pct
        self._lines: list[OrderLine] = []

    def add(self, product: Product, qty: int):
        """Add a product to the order."""
        self._lines.append(OrderLine(product, qty))

    def total(self) -> float:
        """Return price of the order with the discount."""
        full_price = sum(line.subtotal() for line in self._lines)

        return full_price * (1 - self._discount_pct / 100)


def demo() -> None:
    # subtotal
    print("OrderLine(Product('Pen', 20), 3).subtotal()", "->", OrderLine(Product('Pen', 20), 3).subtotal())

    # total with discount
    order = Order(10)
    order.add(Product('Pen', 20), 5)
    print('order.total()', "->", order.total())

    # empty order
    print('Order().total()', "->", Order().total())


# --- тести ---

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


if __name__ == "__main__":
    demo()
