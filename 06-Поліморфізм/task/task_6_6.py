"""Задача 6.6 — Calculator, describe."""

from functools import singledispatch

import pytest


class Calculator:
    """Adds numbers or joins strings."""

    def add(self, *args):
        """Return sum of numbers or joined strings."""
        if all(isinstance(arg, str) for arg in args) and args:
            return "".join(args)

        return sum(args)


@singledispatch
def describe(x) -> str:
    """Describe a value of any other type."""
    return f"Unknown object: {x}"


@describe.register
def _(x: int) -> str:
    """Describe an integer."""
    return f"Integer {x}"


@describe.register
def _(x: float) -> str:
    """Describe a float."""
    return f"Float {x}"


@describe.register
def _(x: str) -> str:
    """Describe a string."""
    return f"String of length {len(x)}"


@describe.register
def _(x: list) -> str:
    """Describe a list."""
    return f"List with {len(x)} items"


@describe.register
def _(x: dict) -> str:
    """Describe a dictionary."""
    return f"Dictionary with {len(x)} keys"


def demo() -> None:
    # add numbers
    print('Calculator().add(1, 2, 3)', "->", Calculator().add(1, 2, 3))

    # add strings
    print("Calculator().add('a', 'b')", "->", Calculator().add('a', 'b'))


# --- тести ---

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


if __name__ == "__main__":
    demo()
