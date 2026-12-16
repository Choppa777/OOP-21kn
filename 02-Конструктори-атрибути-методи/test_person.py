"""Тести для Person (задача 2.8)."""

from person import Person


def test_create() -> None:
    p = Person("Іван", "Коваль")
    assert p.first_name == "Іван"
    assert p.last_name == "Коваль"


def test_from_full_name() -> None:
    p = Person.from_full_name("Олена Шевченко")
    assert p.first_name == "Олена"
    assert p.last_name == "Шевченко"


def test_from_full_name_three_parts() -> None:
    p = Person.from_full_name("Марія Іванівна Петренко")
    assert p.first_name == "Марія"
    assert p.last_name == "Петренко"


def test_full_name() -> None:
    p = Person("Іван", "Коваль")
    assert p.full_name() == "Іван Коваль"


def test_initials() -> None:
    p = Person("Іван", "Коваль")
    assert p.initials() == "І.К."


def test_from_full_name_invalid() -> None:
    try:
        Person.from_full_name("OnlyOne")
        assert False
    except ValueError:
        pass
