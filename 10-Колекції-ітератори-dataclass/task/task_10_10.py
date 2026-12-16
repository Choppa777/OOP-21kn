"""Задача 10.10 — Inventory."""

from collections.abc import MutableMapping

import pytest


class Inventory(MutableMapping):
    """Mapping of a product code (sku) to its quantity."""

    def __init__(self, items: dict[str, int] | None = None):
        """Create an inventory."""
        self._items: dict[str, int] = {}
        self.update(items or {})

    def __getitem__(self, sku: str) -> int:
        """Return quantity of the product."""
        return self._items[sku]

    def __setitem__(self, sku: str, quantity: int):
        """Set a non-negative integer quantity."""
        if not isinstance(quantity, int) or quantity < 0:
            raise ValueError("Quantity must be a non-negative integer.")

        self._items[sku] = quantity

    def __delitem__(self, sku: str):
        """Remove the product."""
        del self._items[sku]

    def __iter__(self):
        """Iterate over product codes."""
        return iter(self._items)

    def __len__(self) -> int:
        """Return number of different products."""
        return len(self._items)

    def total(self) -> int:
        """Return quantity of all products."""
        return sum(self._items.values())


def demo() -> None:
    # total
    print("Inventory({'a': 2, 'b': 3}).total()", "->", Inventory({'a': 2, 'b': 3}).total())

    # free mapping methods
    inventory = Inventory({'a': 2})
    inventory.update({'b': 3})
    print("inventory.get('c', 0)", "->", inventory.get('c', 0))
    print("inventory.pop('a')", "->", inventory.pop('a'))
    print('list(inventory.items())', "->", list(inventory.items()))
    print('inventory', "->", inventory)


# --- тести ---

def test_total():
    assert Inventory({"a": 2, "b": 3}).total() == 5


def test_free_mapping_methods():
    inventory = Inventory({"a": 2})

    inventory.update({"b": 3})

    assert inventory.get("c", 0) == 0
    assert inventory.pop("a") == 2
    assert list(inventory.items()) == [("b", 3)]
    assert inventory == {"b": 3}


@pytest.mark.parametrize("quantity", [-1, 1.5, "2"])
def test_incorrect_quantity_fails(quantity):
    with pytest.raises(ValueError):
        Inventory({"a": quantity})


if __name__ == "__main__":
    demo()
