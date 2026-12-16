"""Тести для Temperature (тема 03)."""

import pytest

from temperature import Temperature


def test_fahrenheit_is_calculated():
    assert Temperature(100).fahrenheit == 212


def test_set_fahrenheit_changes_celsius():
    temperature = Temperature()

    temperature.fahrenheit = 212

    assert temperature.celsius == 100


def test_below_absolute_zero_fails():
    with pytest.raises(ValueError):
        Temperature(-274)
