"""Тести до задачі 9.5."""

import pytest

from task_9_5 import Database, Transaction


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
