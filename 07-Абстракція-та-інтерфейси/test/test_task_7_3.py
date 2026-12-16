"""Тести до задачі 7.3."""

import pytest

from task_7_3 import backup, CountingStorage, MemoryStorage, Storage


def test_cannot_create_storage():
    with pytest.raises(TypeError):
        Storage()


def test_load_missing_key_fails():
    with pytest.raises(KeyError):
        MemoryStorage().load("key")


def test_counting_storage():
    storage = CountingStorage(MemoryStorage())

    storage.save("a", 1)
    storage.load("a")
    storage.delete("a")

    assert storage.operations == 3


def test_backup():
    source = MemoryStorage()
    source.save("a", 1)
    target = MemoryStorage()

    backup(source, target)

    assert target.load("a") == 1
