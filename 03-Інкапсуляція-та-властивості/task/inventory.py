"""Тема 03 — Inventory."""

import pytest


class Inventory:
    """Warehouse that stores quantities of products."""

    def __init__(self):
        """Create an empty warehouse."""
        self._items: dict[str, int] = {}

    def add(self, name: str, quantity: int):
        """Add some amount of a product."""
        self._check_quantity(quantity)
        self._items[name] = self.quantity(name) + quantity

    def remove(self, name: str, quantity: int):
        """Remove some amount of a product."""
        self._check_quantity(quantity)

        if quantity > self.quantity(name):
            raise ValueError("Not enough products.")

        self._items[name] -= quantity

        if self._items[name] == 0:
            del self._items[name]

    def quantity(self, name: str) -> int:
        """Return amount of a product."""
        return self._items.get(name, 0)

    def items(self) -> dict[str, int]:
        """Return a copy of all products."""
        return dict(self._items)

    @staticmethod
    def _check_quantity(quantity: int):
        """Reject quantities that are not positive."""
        if quantity <= 0:
            raise ValueError("Quantity must be positive.")


def demo() -> None:
    # add sums quantity
    inventory = Inventory()
    inventory.add('apple', 2)
    inventory.add('apple', 3)
    print("inventory.quantity('apple')", "->", inventory.quantity('apple'))

    # items returns copy
    inventory = Inventory()
    inventory.add('apple', 1)
    inventory.items()['apple'] = 100
    print("inventory.quantity('apple')", "->", inventory.quantity('apple'))


# --- тести ---

def test_add_sums_quantity():
    inventory = Inventory()

    inventory.add("apple", 2)
    inventory.add("apple", 3)

    assert inventory.quantity("apple") == 5


def test_remove_more_than_exists_fails():
    inventory = Inventory()
    inventory.add("apple", 1)

    with pytest.raises(ValueError):
        inventory.remove("apple", 2)


def test_items_returns_copy():
    inventory = Inventory()
    inventory.add("apple", 1)

    inventory.items()["apple"] = 100

    assert inventory.quantity("apple") == 1


if __name__ == "__main__":
    demo()
