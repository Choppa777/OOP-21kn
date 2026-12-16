"""Тести до задачі 10.10."""

import pytest

from task_10_10 import Inventory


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
