"""Тести для Temperature (задача 2.2)."""

from temperature import Temperature


def test_celsius() -> None:
    t = Temperature(25)
    assert t.celsius == 25


def test_from_fahrenheit() -> None:
    t = Temperature.from_fahrenheit(77)
    assert abs(t.celsius - 25) < 1e-9


def test_from_kelvin() -> None:
    t = Temperature.from_kelvin(273.15)
    assert abs(t.celsius) < 1e-9


def test_to_fahrenheit() -> None:
    t = Temperature(0)
    assert t.to_fahrenheit() == 32


def test_is_valid() -> None:
    assert Temperature.is_valid(0)
    assert Temperature.is_valid(-273.15)
    assert not Temperature.is_valid(-274)


def test_below_absolute_zero_raises() -> None:
    try:
        Temperature(-300)
        assert False
    except ValueError:
        pass


def test_roundtrip() -> None:
    t = Temperature(36.6)
    f = t.to_fahrenheit()
    t2 = Temperature.from_fahrenheit(f)
    assert abs(t2.celsius - 36.6) < 1e-9
