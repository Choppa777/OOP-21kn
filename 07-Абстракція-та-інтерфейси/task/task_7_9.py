"""Задача 7.9 — Plugin, ExclaimPlugin, PluginManager, UpperPlugin."""

from abc import ABC, abstractmethod

import pytest


class Plugin(ABC):
    """Abstract plugin that processes text."""

    @property
    @abstractmethod
    def name(self) -> str:
        """Name of the plugin."""

    @abstractmethod
    def run(self, data: str) -> str:
        pass


class ExclaimPlugin(Plugin):
    """Adds an exclamation mark."""

    @property
    def name(self) -> str:
        return "exclaim"

    def run(self, data: str) -> str:
        return f"{data}!"


class PluginManager:
    """Registers plugins and runs them."""

    def __init__(self):
        self._plugins: list[Plugin] = []

    def register(self, cls: type):
        if not (isinstance(cls, type) and issubclass(cls, Plugin)):
            raise TypeError("Expected a subclass of Plugin.")

        self._plugins.append(cls())

    def run_all(self, data: str) -> str:
        for plugin in self._plugins:
            data = plugin.run(data)

        return data


class UpperPlugin(Plugin):
    """Makes all letters big."""

    @property
    def name(self) -> str:
        return "upper"

    def run(self, data: str) -> str:
        return data.upper()


def demo() -> None:
    # run all
    manager = PluginManager()
    manager.register(UpperPlugin)
    manager.register(ExclaimPlugin)
    print("manager.run_all('hi')", "->", manager.run_all('hi'))


# --- тести ---

def test_cannot_create_plugin():
    with pytest.raises(TypeError):
        Plugin()


def test_run_all():
    manager = PluginManager()
    manager.register(UpperPlugin)
    manager.register(ExclaimPlugin)

    assert manager.run_all("hi") == "HI!"


def test_register_other_class_fails():
    with pytest.raises(TypeError):
        PluginManager().register(str)


if __name__ == "__main__":
    demo()
