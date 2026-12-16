"""Тема 03 — Person."""

import pytest


class Person:
    """Person with a validated name and age."""

    MAX_AGE = 150
    ADULT_AGE = 18

    def __init__(self, name: str, age: int):
        """Create a person."""
        self.name = name
        self.age = age

    @property
    def name(self) -> str:
        """Name without spaces around it."""
        return self._name

    @name.setter
    def name(self, value: str):
        """Set a name that is not empty."""
        value = value.strip()

        if not value:
            raise ValueError("Name can't be empty.")

        self._name = value

    @property
    def age(self) -> int:
        """Age in years."""
        return self._age

    @age.setter
    def age(self, value: int):
        """Set an age from 0 to 150."""
        if value < 0 or value > self.MAX_AGE:
            raise ValueError("Age must be between 0 and 150.")

        self._age = value

    @property
    def is_adult(self) -> bool:
        """Whether the person is an adult."""
        return self.age >= self.ADULT_AGE


def demo() -> None:
    # name is stripped
    print("Person('  Ivan  ', 20).name", "->", Person('  Ivan  ', 20).name)

    # is adult
    print("Person('Ivan', 18).is_adult", "->", Person('Ivan', 18).is_adult)
    print("Person('Olena', 17).is_adult", "->", Person('Olena', 17).is_adult)


# --- тести ---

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


if __name__ == "__main__":
    demo()
