"""Задача 10.6 — SortedList."""

from bisect import bisect_left, insort

import pytest


class SortedList:
    """List that is always sorted."""

    def __init__(self, items=()):
        """Create a list from any items."""
        self._items = sorted(items)

    def add(self, item):
        """Insert an item to its place."""
        insort(self._items, item)

    def remove(self, item):
        """Remove an item. Raise ValueError if there is none."""
        if item not in self:
            raise ValueError(f"{item} is not in the list.")

        del self._items[bisect_left(self._items, item)]

    def __contains__(self, item) -> bool:
        """Search the item with binary search."""
        index = bisect_left(self._items, item)

        return index < len(self._items) and self._items[index] == item

    def __len__(self) -> int:
        """Return number of items."""
        return len(self._items)

    def __getitem__(self, index):
        """Return an item or a slice."""
        return self._items[index]

    def __iter__(self):
        """Iterate in sorted order."""
        return iter(self._items)

    def __repr__(self) -> str:
        """Return representation of the list."""
        return f"SortedList({self._items})"


def demo() -> None:
    # stays sorted
    numbers = SortedList([3, 1])
    numbers.add(2)
    print('list(numbers)', "->", list(numbers))
    print('numbers[0]', "->", numbers[0])

    # remove
    numbers = SortedList([1, 2, 2])
    numbers.remove(2)
    print('len(numbers)', "->", len(numbers))
    print('repr(numbers)', "->", repr(numbers))


# --- тести ---

def test_stays_sorted():
    numbers = SortedList([3, 1])

    numbers.add(2)

    assert list(numbers) == [1, 2, 3]
    assert numbers[0] == 1


def test_contains():
    numbers = SortedList([1, 3])

    assert 3 in numbers
    assert 2 not in numbers
    assert 5 not in numbers


def test_remove():
    numbers = SortedList([1, 2, 2])

    numbers.remove(2)

    assert len(numbers) == 2
    assert repr(numbers) == "SortedList([1, 2])"


def test_remove_missing_item_fails():
    with pytest.raises(ValueError):
        SortedList().remove(1)


if __name__ == "__main__":
    demo()
