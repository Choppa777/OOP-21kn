"""Тести для Person (тема 03)."""

import pytest

from person import Person


def test_name_is_stripped():
    assert Person("  Ivan  ", 20).name == "Ivan"


@pytest.mark.parametrize("name, age", [(" ", 20), ("Ivan", -1),
                                       ("Ivan", 151)])
def test_incorrect_data_fails(name, age):
    with pytest.raises(ValueError):
        Person(name, age)


def test_is_adult():
    assert Person("Ivan", 18).is_adult
    assert not Person("Olena", 17).is_adult
