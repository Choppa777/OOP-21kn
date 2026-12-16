"""Тести для Thermostat (тема 03)."""

import pytest

from thermostat import Thermostat


@pytest.mark.parametrize("value, expected", [(5, 10), (20, 20), (40, 30)])
def test_target_is_clamped(value, expected):
    assert Thermostat(10, 30, value).target == expected


def test_heating_needed():
    thermostat = Thermostat(10, 30, 22)

    assert thermostat.heating_needed(18)
    assert not thermostat.heating_needed(22)


def test_incorrect_range_fails():
    with pytest.raises(ValueError):
        Thermostat(30, 10, 20)
