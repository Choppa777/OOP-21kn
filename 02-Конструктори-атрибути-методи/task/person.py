"""Тема 02 — Person."""

import pytest


class Person:
    """Person with a first and a last name."""

    def __init__(self, first_name: str, last_name: str):
        """Create a person."""
        if not first_name or not last_name:
            raise ValueError("Name can't be empty.")

        self.first_name = first_name
        self.last_name = last_name

    @classmethod
    def from_full_name(cls, full_name: str) -> "Person":
        """Create a person from a string like 'Іван Коваль'."""
        parts = full_name.split()

        if len(parts) != 2:
            raise ValueError("Expected first name and last name.")

        return cls(parts[0], parts[1])

    def full_name(self) -> str:
        """Return first and last name."""
        return f"{self.first_name} {self.last_name}"

    def initials(self) -> str:
        """Return initials like 'І.К.'."""
        return f"{self.first_name[0]}.{self.last_name[0]}."


def demo() -> None:
    # from full name
    person = Person.from_full_name('Іван Коваль')
    print('person.full_name()', "->", person.full_name())

    # initials
    print("Person('Іван', 'Коваль').initials()", "->", Person('Іван', 'Коваль').initials())


# --- тести ---

def test_from_full_name():
    person = Person.from_full_name("Іван Коваль")

    assert person.full_name() == "Іван Коваль"


def test_initials():
    assert Person("Іван", "Коваль").initials() == "І.К."


def test_one_word_fails():
    with pytest.raises(ValueError):
        Person.from_full_name("Іван")


if __name__ == "__main__":
    demo()
