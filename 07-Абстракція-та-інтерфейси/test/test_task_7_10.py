"""Тести до задачі 7.10."""

import pytest

from task_7_10 import copy, MemoryFile, ReadOnlyFile, Readable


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
