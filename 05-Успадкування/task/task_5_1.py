"""Задача 5.1 — Animal, Cat, Cow, Dog."""

import pytest


class Animal:
    """Base animal with a name."""

    def __init__(self, name: str):
        self.name = name

    def speak(self) -> str:
        raise NotImplementedError

    def intro(self) -> str:
        return f"I am {self.name}. {self.speak()}"


class Cat(Animal):
    """Cat is an animal that says 'Meow!'."""

    def speak(self) -> str:
        return "Meow!"


class Cow(Animal):
    """Cow is an animal that says 'Moo!'."""

    def speak(self) -> str:
        return "Moo!"


class Dog(Animal):
    """Dog is an animal that says 'Woof!'."""

    def speak(self) -> str:
        return "Woof!"


def demo() -> None:
    # intro uses child speak
    print("Dog('Rex').intro()", "->", Dog('Rex').intro())

    # dog is animal
    print("isinstance(Dog('Rex'), Animal)", "->", isinstance(Dog('Rex'), Animal))


# --- тести ---

@pytest.mark.parametrize("cls, sound", [
    (Dog, "Woof!"), (Cat, "Meow!"), (Cow, "Moo!"),
])
def test_speak(cls, sound):
    assert cls("Bob").speak() == sound


def test_intro_uses_child_speak():
    assert Dog("Rex").intro() == "I am Rex. Woof!"


def test_dog_is_animal():
    assert isinstance(Dog("Rex"), Animal)


def test_base_speak_is_not_implemented():
    with pytest.raises(NotImplementedError):
        Animal("Bob").speak()


if __name__ == "__main__":
    demo()
