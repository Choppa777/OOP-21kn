"""Задача 7.10 — Readable, Writable, copy, MemoryFile, ReadOnlyFile."""

from abc import ABC, abstractmethod

import pytest


class Readable(ABC):
    """Something that can be read."""

    @abstractmethod
    def read(self) -> str:
        pass


class Writable(ABC):
    """Something that can be written to."""

    @abstractmethod
    def write(self, text: str):
        pass


def copy(src: Readable, dst: Writable):
    if not isinstance(src, Readable):
        raise TypeError("Source must be Readable.")

    if not isinstance(dst, Writable):
        raise TypeError("Destination must be Writable.")

    dst.write(src.read())


class MemoryFile(Readable, Writable):
    """File in memory that can be read and written."""

    def __init__(self, text: str = ""):
        self._text = text

    def read(self) -> str:
        return self._text

    def write(self, text: str):
        self._text = text


class ReadOnlyFile(Readable):
    """File that can only be read."""

    def __init__(self, text: str):
        self._text = text

    def read(self) -> str:
        return self._text


def demo() -> None:
    # copy
    target = MemoryFile()
    copy(ReadOnlyFile('text'), target)
    print('target.read()', "->", target.read())


# --- тести ---

def test_cannot_create_readable():
    with pytest.raises(TypeError):
        Readable()


def test_copy():
    target = MemoryFile()

    copy(ReadOnlyFile("text"), target)

    assert target.read() == "text"


def test_copy_to_read_only_fails():
    with pytest.raises(TypeError):
        copy(MemoryFile("a"), ReadOnlyFile("b"))


def test_copy_from_not_readable_fails():
    with pytest.raises(TypeError):
        copy("text", MemoryFile())


if __name__ == "__main__":
    demo()
