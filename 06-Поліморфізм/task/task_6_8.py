"""Задача 6.8 — Box, largest, TypedList."""

import pytest


class Box:
    """Box that is compared by its volume."""

    def __init__(self, volume: float):
        """Create a box."""
        self.volume = volume

    def __lt__(self, other: "Box") -> bool:
        """Compare boxes by volume."""
        return self.volume < other.volume


def largest(items, key=None):
    """Return the largest item. Fails if there are no items."""
    return max(items, key=key)


class TypedList:
    """List that accepts items of only one type."""

    def __init__(self, item_type: type):
        """Create an empty list for the type."""
        self.item_type = item_type
        self._items = []

    def append(self, item):
        """Add an item of the correct type."""
        if not isinstance(item, self.item_type):
            raise TypeError(f"Expected {self.item_type.__name__}.")

        self._items.append(item)

    def __getitem__(self, index: int):
        """Return item by index."""
        return self._items[index]

    def __len__(self) -> int:
        """Return number of items."""
        return len(self._items)


def demo() -> None:
    # largest with key
    print("largest(['aaa', 'b'], key=len)", "->", largest(['aaa', 'b'], key=len))

    # largest custom class
    big = Box(10)
    print('largest([Box(1), big])', "->", largest([Box(1), big]))

    # typed list accepts type
    numbers = TypedList(int)
    numbers.append(1)
    print('numbers[0]', "->", numbers[0])
    print('len(numbers)', "->", len(numbers))


# --- тести ---

def test_largest_with_key():
    assert largest(["aaa", "b"], key=len) == "aaa"


def test_largest_custom_class():
    big = Box(10)

    assert largest([Box(1), big]) is big


def test_typed_list_accepts_type():
    numbers = TypedList(int)

    numbers.append(1)

    assert numbers[0] == 1
    assert len(numbers) == 1


def test_typed_list_rejects_other_type():
    with pytest.raises(TypeError):
        TypedList(int).append("1")


if __name__ == "__main__":
    demo()
