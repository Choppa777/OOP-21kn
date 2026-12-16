"""Тести для Registry (тема 02)."""

import pytest

from registry import Registry


@pytest.fixture(autouse=True)
def clear_registry():
    Registry.clear()


def test_all_returns_every_instance():
    first = Registry("first")
    second = Registry("second")

    assert Registry.all() == [first, second]


def test_find_by_name():
    item = Registry("item")

    assert Registry.find("item") is item
    assert Registry.find("other") is None


def test_clear_removes_instances():
    Registry("item")

    Registry.clear()

    assert Registry.all() == []
