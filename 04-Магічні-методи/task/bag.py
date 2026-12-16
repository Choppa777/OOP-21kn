"""Тема 04 — Bag."""

import pytest


class Bag:
    """Multiset: every item can be stored several times."""

    def __init__(self, items=()):
        self._counts: dict = {}

        for item in items:
            self[item] += 1

    def __getitem__(self, item) -> int:
        return self._counts.get(item, 0)

    def __setitem__(self, item, count: int):
        if count < 0:
            raise ValueError("Count can't be negative.")

        if count == 0:
            self._counts.pop(item, None)
        else:
            self._counts[item] = count

    def __len__(self):
        return sum(self._counts.values())

    def __contains__(self, item):
        return item in self._counts

    def __iter__(self):
        for item, count in self._counts.items():
            for _ in range(count):
                yield item

    def __add__(self, other):
        if not isinstance(other, Bag):
            return NotImplemented

        return Bag([*self, *other])

    def __eq__(self, other):
        if not isinstance(other, Bag):
            return NotImplemented

        return self._counts == other._counts

    def __str__(self):
        return ", ".join(map(str, self))

    def __repr__(self):
        return f"Bag({list(self)})"


def demo() -> None:
    # get and set count
    bag = Bag()
    print("bag['a']", "->", bag['a'])
    bag['a'] = 2
    print("bag['a']", "->", bag['a'])
    print('len(bag)', "->", len(bag))

    # add merges bags
    result = Bag('ab') + Bag('a')
    print('result', "->", result)

    # iterates with repeats
    print("sorted(Bag('aba'))", "->", sorted(Bag('aba')))


# --- тести ---

def test_get_and_set_count():
    bag = Bag()

    assert bag["a"] == 0
    bag["a"] = 2

    assert bag["a"] == 2
    assert len(bag) == 2
    assert "a" in bag


def test_add_merges_bags():
    result = Bag("ab") + Bag("a")

    assert result == Bag("aab")


def test_iterates_with_repeats():
    assert sorted(Bag("aba")) == ["a", "a", "b"]


def test_negative_count_fails():
    with pytest.raises(ValueError):
        Bag()["a"] = -1


if __name__ == "__main__":
    demo()
