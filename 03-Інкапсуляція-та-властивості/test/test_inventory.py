"""Тести для Inventory (тема 03)."""

import pytest

from inventory import Inventory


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
