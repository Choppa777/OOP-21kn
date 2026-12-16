"""Тести для Bag (тема 04)."""

import pytest

from bag import Bag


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
