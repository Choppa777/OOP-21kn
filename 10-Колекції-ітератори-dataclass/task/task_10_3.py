"""Задача 10.3 — CartItem, Cart."""

from dataclasses import dataclass, field

import pytest


@dataclass
class CartItem:
    """Position of a cart."""

    name: str
    price: float
    qty: int

    def total(self) -> float:
        """Return price of the position."""
        return self.price * self.qty


@dataclass
class Cart:
    """Cart with its own list of positions."""

    items: list[CartItem] = field(default_factory=list)

    def add(self, name: str, price: float, qty: int):
        """Add a position to the cart."""
        if price < 0 or qty <= 0:
            raise ValueError("Incorrect price or quantity.")

        self.items.append(CartItem(name, price, qty))

    def total(self) -> float:
        """Return price of all positions."""
        return sum(item.total() for item in self.items)


def demo() -> None:
    # total
    cart = Cart()
    cart.add('pen', 20, 2)
    cart.add('bag', 500, 1)
    print('cart.total()', "->", cart.total())

    # carts do not share items
    first = Cart()
    first.add('pen', 20, 1)
    print('Cart().items', "->", Cart().items)


# --- тести ---

def test_total():
    cart = Cart()
    cart.add("pen", 20, 2)
    cart.add("bag", 500, 1)

    assert cart.total() == 540


def test_carts_do_not_share_items():
    first = Cart()
    first.add("pen", 20, 1)

    assert Cart().items == []


def test_list_default_is_forbidden():
    with pytest.raises(ValueError):
        @dataclass
        class WrongCart:
            items: list = []


def test_incorrect_quantity_fails():
    with pytest.raises(ValueError):
        Cart().add("pen", 20, 0)


if __name__ == "__main__":
    demo()
