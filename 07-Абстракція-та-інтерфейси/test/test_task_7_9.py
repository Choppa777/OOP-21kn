"""Тести до задачі 7.9."""

import pytest

from task_7_9 import ExclaimPlugin, Plugin, PluginManager, UpperPlugin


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
