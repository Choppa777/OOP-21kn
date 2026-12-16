"""Тема 02 — Temperature."""

import pytest


class Temperature:
    """Temperature stored in degrees Celsius."""

    ABSOLUTE_ZERO = -273.15

    def __init__(self, celsius: float):
        """Create temperature that is not below absolute zero."""
        if not self.is_valid(celsius):
            raise ValueError("Temperature is below absolute zero.")

        self.celsius = celsius

    @classmethod
    def from_fahrenheit(cls, fahrenheit: float) -> "Temperature":
        """Create temperature from degrees Fahrenheit."""
        return cls((fahrenheit - 32) * 5 / 9)

    @classmethod
    def from_kelvin(cls, kelvin: float) -> "Temperature":
        """Create temperature from kelvins."""
        return cls(kelvin + cls.ABSOLUTE_ZERO)

    @staticmethod
    def is_valid(celsius: float) -> bool:
        """Check that temperature is physically possible."""
        return celsius >= Temperature.ABSOLUTE_ZERO

    def to_fahrenheit(self) -> float:
        """Return temperature in degrees Fahrenheit."""
        return self.celsius * 9 / 5 + 32


def demo() -> None:
    # from fahrenheit
    print('Temperature.from_fahrenheit(212).celsius', "->", Temperature.from_fahrenheit(212).celsius)

    # from kelvin
    print('Temperature.from_kelvin(273.15).celsius', "->", Temperature.from_kelvin(273.15).celsius)

    # to fahrenheit
    print('Temperature(0).to_fahrenheit()', "->", Temperature(0).to_fahrenheit())


# --- тести ---

def test_from_fahrenheit():
    assert Temperature.from_fahrenheit(212).celsius == 100


def test_from_kelvin():
    assert Temperature.from_kelvin(273.15).celsius == pytest.approx(0)


def test_to_fahrenheit():
    assert Temperature(0).to_fahrenheit() == 32


def test_below_absolute_zero_fails():
    assert not Temperature.is_valid(-300)
    with pytest.raises(ValueError):
        Temperature(-300)


if __name__ == "__main__":
    demo()
