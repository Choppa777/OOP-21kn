"""Задача 9.5 — Database, Transaction."""

import copy

import pytest


class Database:
    """Database that stores data in a dictionary."""

    def __init__(self, data: dict | None = None):
        """Create a database."""
        self.data = dict(data or {})


class Transaction:
    """Rolls back changes if an error happens inside 'with'."""

    def __init__(self, db: Database):
        """Create a transaction for the database."""
        self.db = db
        self._snapshot = {}

    def __enter__(self) -> Database:
        """Save the current data."""
        self._snapshot = copy.deepcopy(self.db.data)

        return self.db

    def __exit__(self, exc_type, exc_value, traceback) -> bool:
        """Restore data on error. The error is not suppressed."""
        if exc_type is not None:
            self.db.data.clear()
            self.db.data.update(self._snapshot)

        return False


def demo() -> None:
    print("Демо відсутнє: поведінку див. у тестах нижче.")


# --- тести ---

def test_changes_are_saved():
    db = Database()

    with Transaction(db):
        db.data["a"] = 1

    assert db.data == {"a": 1}


def test_changes_are_rolled_back():
    db = Database({"a": 1})

    with pytest.raises(RuntimeError):
        with Transaction(db):
            db.data["a"] = 2
            db.data["b"] = 3
            raise RuntimeError

    assert db.data == {"a": 1}


def test_nested_values_are_restored():
    db = Database({"list": [1]})

    with pytest.raises(RuntimeError):
        with Transaction(db):
            db.data["list"].append(2)
            raise RuntimeError

    assert db.data == {"list": [1]}


if __name__ == "__main__":
    demo()
