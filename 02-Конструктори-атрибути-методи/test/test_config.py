"""Тести для Config (тема 02)."""

import pytest

from config import Config


def test_get_returns_default():
    assert Config().get("theme") == "light"


def test_set_does_not_affect_other_object():
    first = Config()
    second = Config()

    first.set("theme", "dark")

    assert first.get("theme") == "dark"
    assert second.get("theme") == "light"


def test_unknown_key_fails():
    with pytest.raises(KeyError):
        Config().get("unknown")
