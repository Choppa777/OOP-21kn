"""Тема 02 — Config."""

import pytest


class Config:
    """Settings with default values shared by all objects."""

    defaults = {"theme": "light", "language": "uk"}

    def __init__(self):
        """Create config without own settings."""
        self._settings: dict[str, str] = {}

    def set(self, key: str, value: str):
        """Set a value only for this object."""
        self._settings[key] = value

    def get(self, key: str) -> str:
        """Return own value or the default one."""
        if key in self._settings:
            return self._settings[key]

        return self.defaults[key]


def demo() -> None:
    # get returns default
    print("Config().get('theme')", "->", Config().get('theme'))

    # set does not affect other object
    first = Config()
    second = Config()
    first.set('theme', 'dark')
    print("first.get('theme')", "->", first.get('theme'))
    print("second.get('theme')", "->", second.get('theme'))


# --- тести ---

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


if __name__ == "__main__":
    demo()
