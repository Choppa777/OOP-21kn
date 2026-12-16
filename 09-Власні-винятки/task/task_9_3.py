"""Задача 9.3 — AppError, ConfigError, load_port."""

import pytest


class AppError(Exception):
    """Base error of the application."""


class ConfigError(AppError):
    """Configuration is incorrect."""

    def __init__(self, key: str, message: str):
        """Remember the key and the message."""
        super().__init__(f"{key}: {message}")
        self.key = key
        self.message = message


MIN_PORT = 1
MAX_PORT = 65535


def load_port(config: dict) -> int:
    """Return the port from the config."""
    try:
        port = int(config["port"])
    except KeyError as error:
        raise ConfigError("port", "is missing") from error
    except ValueError as error:
        raise ConfigError("port", "is not a number") from error

    if not MIN_PORT <= port <= MAX_PORT:
        raise ConfigError("port", "is out of range")

    return port


def demo() -> None:
    # load port
    print("load_port({'port': '8080'})", "->", load_port({'port': '8080'}))


# --- тести ---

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


if __name__ == "__main__":
    demo()
