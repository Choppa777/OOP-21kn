"""Тести до задачі 9.3."""

import pytest

from task_9_3 import load_port, ConfigError


def test_load_port():
    assert load_port({"port": "8080"}) == 8080


@pytest.mark.parametrize("config, cause", [
    ({}, KeyError), ({"port": "abc"}, ValueError),
])
def test_cause_is_saved(config, cause):
    with pytest.raises(ConfigError) as info:
        load_port(config)

    assert isinstance(info.value.__cause__, cause)


@pytest.mark.parametrize("port", [0, 65536])
def test_port_out_of_range(port):
    with pytest.raises(ConfigError):
        load_port({"port": port})
