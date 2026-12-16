"""Тести до задачі 5.7."""

from task_5_7 import Duck, Flyer, Swimmer, Walker


def test_move_returns_all_ways():
    assert Duck().move() == ["fly", "swim", "walk"]


def test_mro_order():
    assert Duck.__mro__[1:4] == (Flyer, Swimmer, Walker)


def test_duck_is_every_parent():
    assert isinstance(Duck(), (Flyer, Swimmer, Walker))
    assert isinstance(Duck(), Swimmer)
