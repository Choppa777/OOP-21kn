"""Тести для Version (тема 04)."""

import pytest

from version import Version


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
