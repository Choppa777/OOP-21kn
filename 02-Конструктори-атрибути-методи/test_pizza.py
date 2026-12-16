"""Тести для Pizza (задача 2.9)."""

from pizza import Pizza


def test_default() -> None:
    p = Pizza()
    assert p.size == 30
    assert p.toppings == []
    assert p.price() == 140


def test_add_chain() -> None:
    p = Pizza().add("сир").add("гриби")
    assert p.toppings == ["сир", "гриби"]
    assert p.price() == 160


def test_custom_size() -> None:
    p = Pizza(40)
    assert p.price() == 200


def test_with_initial_toppings() -> None:
    p = Pizza(25, ["пепероні"])
    assert p.price() == 110


def test_lists_are_independent() -> None:
    shared = ["сир"]
    a = Pizza(30, shared)
    b = Pizza(30, shared)
    a.add("гриби")
    assert a.toppings == ["сир", "гриби"]
    assert b.toppings == ["сир"]
    assert shared == ["сир"]


def test_invalid_size_raises() -> None:
    try:
        Pizza(50)
        assert False
    except ValueError:
        pass
