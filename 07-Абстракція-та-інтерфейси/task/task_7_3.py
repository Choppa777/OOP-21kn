"""Задача 7.3 — Storage, backup, CountingStorage, MemoryStorage."""

from abc import ABC, abstractmethod

import pytest


class Storage(ABC):
    """Interface of a key-value storage."""

    @abstractmethod
    def save(self, key: str, value):
        pass

    @abstractmethod
    def load(self, key: str):
        """Return a value. Raise KeyError if there is no key."""

    @abstractmethod
    def delete(self, key: str):
        pass

    @abstractmethod
    def keys(self) -> list[str]:
        pass


def backup(src: Storage, dst: Storage):
    for key in src.keys():
        dst.save(key, src.load(key))


class CountingStorage(Storage):
    """Wrapper that counts operations of another storage."""

    def __init__(self, storage: Storage):
        self._storage = storage
        self.operations = 0

    def save(self, key: str, value):
        self.operations += 1
        self._storage.save(key, value)

    def load(self, key: str):
        self.operations += 1
        return self._storage.load(key)

    def delete(self, key: str):
        self.operations += 1
        self._storage.delete(key)

    def keys(self) -> list[str]:
        self.operations += 1
        return self._storage.keys()


class MemoryStorage(Storage):
    """Storage that keeps data in a dictionary."""

    def __init__(self):
        self._data = {}

    def save(self, key: str, value):
        self._data[key] = value

    def load(self, key: str):
        return self._data[key]

    def delete(self, key: str):
        del self._data[key]

    def keys(self) -> list[str]:
        return list(self._data)


def demo() -> None:
    # counting storage
    storage = CountingStorage(MemoryStorage())
    storage.save('a', 1)
    storage.load('a')
    storage.delete('a')
    print('storage.operations', "->", storage.operations)

    # backup
    source = MemoryStorage()
    source.save('a', 1)
    target = MemoryStorage()
    backup(source, target)
    print("target.load('a')", "->", target.load('a'))


# --- тести ---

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


if __name__ == "__main__":
    demo()
