"""Тема 04 — Version."""

import re
from functools import total_ordering

import pytest


@total_ordering
class Version:
    """Version like '1.2.10'."""

    PATTERN = re.compile(r"\d+(\.\d+)*")

    def __init__(self, text: str):
        if not self.PATTERN.fullmatch(text):
            raise ValueError("Incorrect version format.")

        self._parts = tuple(int(part) for part in text.split("."))

    def __eq__(self, other):
        if not isinstance(other, Version):
            return NotImplemented

        return self._parts == other._parts

    def __lt__(self, other):
        if not isinstance(other, Version):
            return NotImplemented

        return self._parts < other._parts

    def __hash__(self):
        return hash(self._parts)

    def __str__(self):
        return ".".join(map(str, self._parts))

    def __repr__(self):
        return f"Version('{self}')"


def demo() -> None:
    # compares numbers
    print("Version('1.2.10')", "->", Version('1.2.10'))

    # sorted
    versions = [Version('2.0'), Version('1.10'), Version('1.2')]
    print('list(map(str, sorted(versions)))', "->", list(map(str, sorted(versions))))

    # equal versions have equal hash
    print("hash(Version('1.0'))", "->", hash(Version('1.0')))


# --- тести ---

def test_compares_numbers():
    assert Version("1.2.10") > Version("1.2.9")


def test_sorted():
    versions = [Version("2.0"), Version("1.10"), Version("1.2")]

    assert list(map(str, sorted(versions))) == ["1.2", "1.10", "2.0"]


def test_equal_versions_have_equal_hash():
    assert hash(Version("1.0")) == hash(Version("1.0"))


def test_incorrect_format_fails():
    with pytest.raises(ValueError):
        Version("1..2")


if __name__ == "__main__":
    demo()
