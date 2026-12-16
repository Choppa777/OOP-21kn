"""Тести для Registry (задача 2.10)."""

from registry import Registry


def setup_function() -> None:
    Registry.clear()


def test_all() -> None:
    Registry("a")
    Registry("b")
    names = [r.name for r in Registry.all()]
    assert names == ["a", "b"]


def test_find() -> None:
    Registry("alpha")
    Registry("beta")
    found = Registry.find("alpha")
    assert found is not None
    assert found.name == "alpha"
    assert Registry.find("gamma") is None


def test_clear() -> None:
    Registry("x")
    Registry.clear()
    assert Registry.all() == []


def test_find_first() -> None:
    Registry("dup")
    Registry("dup")
    found = Registry.find("dup")
    assert found is not None
    assert found is Registry.all()[0]


def test_independence() -> None:
    a = Registry("a")
    b = Registry("b")
    assert a.name == "a"
    assert b.name == "b"
