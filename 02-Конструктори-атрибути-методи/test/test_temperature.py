"""Тести для Temperature (тема 02)."""

import pytest

from temperature import Temperature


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
