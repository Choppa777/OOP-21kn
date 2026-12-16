"""Тема 03 — Temperature."""

import pytest


class Temperature:
    """Temperature available in Celsius and Fahrenheit."""

    ABSOLUTE_ZERO = -273.15

    def __init__(self, celsius: float = 0):
        """Create temperature."""
        self.celsius = celsius

    @property
    def celsius(self) -> float:
        """Degrees Celsius."""
        return self._celsius

    @celsius.setter
    def celsius(self, value: float):
        """Set degrees Celsius, not below absolute zero."""
        if value < self.ABSOLUTE_ZERO:
            raise ValueError("Temperature is below absolute zero.")

        self._celsius = value

    @property
    def fahrenheit(self) -> float:
        """Degrees Fahrenheit."""
        return self.celsius * 9 / 5 + 32

    @fahrenheit.setter
    def fahrenheit(self, value: float):
        """Set temperature using degrees Fahrenheit."""
        self.celsius = (value - 32) * 5 / 9


def demo() -> None:
    # fahrenheit is calculated
    print('Temperature(100).fahrenheit', "->", Temperature(100).fahrenheit)

    # set fahrenheit changes celsius
    temperature = Temperature()
    temperature.fahrenheit = 212
    print('temperature.celsius', "->", temperature.celsius)


# --- тести ---

def test_fahrenheit_is_calculated():
    assert Temperature(100).fahrenheit == 212


def test_set_fahrenheit_changes_celsius():
    temperature = Temperature()

    temperature.fahrenheit = 212

    assert temperature.celsius == 100


def test_below_absolute_zero_fails():
    with pytest.raises(ValueError):
        Temperature(-274)


if __name__ == "__main__":
    demo()
