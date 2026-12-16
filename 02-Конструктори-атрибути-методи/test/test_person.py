"""Тести для Person (тема 02)."""

import pytest

from person import Person


def test_from_full_name():
    person = Person.from_full_name("Іван Коваль")

    assert person.full_name() == "Іван Коваль"


def test_initials():
    assert Person("Іван", "Коваль").initials() == "І.К."


def test_one_word_fails():
    with pytest.raises(ValueError):
        Person.from_full_name("Іван")
