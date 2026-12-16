"""Тема 02 — Registry."""

import pytest


class Registry:
    """Remembers every created instance."""

    _instances: list["Registry"] = []

    def __init__(self, name: str):
        """Create an instance and register it."""
        self.name = name
        Registry._instances.append(self)

    @classmethod
    def all(cls) -> list["Registry"]:
        """Return a copy of the instances list."""
        return list(cls._instances)

    @classmethod
    def find(cls, name: str) -> "Registry | None":
        """Return the first instance with the name."""
        for instance in cls._instances:
            if instance.name == name:
                return instance

        return None

    @classmethod
    def clear(cls):
        """Remove all instances from the registry."""
        cls._instances.clear()


def demo() -> None:
    # all returns every instance
    first = Registry('first')
    second = Registry('second')
    print('Registry.all()', "->", Registry.all())

    # find by name
    item = Registry('item')
    print("Registry.find('item')", "->", Registry.find('item'))
    print("Registry.find('other')", "->", Registry.find('other'))

    # clear removes instances
    Registry('item')
    Registry.clear()
    print('Registry.all()', "->", Registry.all())


# --- тести ---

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


if __name__ == "__main__":
    demo()
