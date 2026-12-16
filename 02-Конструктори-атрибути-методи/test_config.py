"""Тести для Config (задача 2.5)."""

from config import Config


def test_default_values() -> None:
    c = Config()
    assert c.get("theme") == "light"
    assert c.get("lang") == "uk"
    assert c.get("timeout") == 30


def test_override() -> None:
    c = Config(theme="dark")
    assert c.get("theme") == "dark"
    assert c.get("lang") == "uk"


def test_set_does_not_affect_other() -> None:
    a = Config()
    b = Config()
    a.set("lang", "en")
    assert a.get("lang") == "en"
    assert b.get("lang") == "uk"


def test_set_new_key() -> None:
    c = Config()
    c.set("debug", True)
    assert c.get("debug") is True


def test_missing_key_raises() -> None:
    c = Config()
    try:
        c.get("nonexistent")
        assert False
    except KeyError:
        pass


def test_independence() -> None:
    a = Config(theme="dark")
    b = Config(theme="blue")
    assert a.get("theme") == "dark"
    assert b.get("theme") == "blue"
