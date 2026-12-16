"""Задача 9.6 — opened, Resource."""

from contextlib import contextmanager

import pytest


@contextmanager
def opened(name: str, log: list[str]):
    """Open a resource and always close it."""
    log.append(f"open {name}")

    try:
        yield name
    finally:
        log.append(f"close {name}")


class Resource:
    """Resource that writes its actions to a log."""

    def __init__(self, name: str, log: list[str]):
        """Create a resource."""
        self.name = name
        self.log = log

    def __enter__(self) -> "Resource":
        """Open the resource."""
        self.log.append(f"open {self.name}")

        return self

    def __exit__(self, exc_type, exc_value, traceback) -> bool:
        """Close the resource."""
        self.log.append(f"close {self.name}")

        return False


def demo() -> None:
    print("Демо відсутнє: поведінку див. у тестах нижче.")


# --- тести ---

def test_nested_resources_close_in_reverse_order():
    log = []

    with Resource("a", log):
        with opened("b", log):
            pass

    assert log == ["open a", "open b", "close b", "close a"]


def test_resource_is_closed_on_error():
    log = []

    with pytest.raises(RuntimeError):
        with Resource("a", log):
            raise RuntimeError

    assert log == ["open a", "close a"]


def test_opened_is_closed_on_error():
    log = []

    with pytest.raises(RuntimeError):
        with opened("b", log):
            raise RuntimeError

    assert log == ["open b", "close b"]


if __name__ == "__main__":
    demo()
