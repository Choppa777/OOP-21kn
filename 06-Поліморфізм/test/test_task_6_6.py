"""Тести до задачі 6.6."""

import pytest

from task_6_6 import Calculator, describe


@pytest.mark.parametrize("value, expected", [
    (1, "Integer 1"), (1.5, "Float 1.5"), ("ab", "String of length 2"),
    ([1], "List with 1 items"), ({}, "Dictionary with 0 keys"),
    (None, "Unknown object: None"),
])
def test_describe(value, expected):
    assert describe(value) == expected


def test_add_numbers():
    assert Calculator().add(1, 2, 3) == 6


def test_add_strings():
    assert Calculator().add("a", "b") == "ab"


def test_add_mixed_types_fails():
    with pytest.raises(TypeError):
        Calculator().add(1, "a")
