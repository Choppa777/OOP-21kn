"""Тести для Car (задача 1.9)."""

from car import Car


def test_range_and_drive() -> None:
    c = Car("Test", 50, 10, 10)  # 100 км запасу
    assert c.range_left() == 100.0
    driven = c.drive(50)
    assert driven == 50.0
    assert abs(c.fuel_level - 5.0) < 1e-9


def test_drive_limited_by_fuel() -> None:
    c = Car("Test", 50, 5, 10)  # 50 км
    driven = c.drive(100)
    assert driven == 50.0
    assert abs(c.fuel_level) < 1e-9


def test_drive_zero() -> None:
    c = Car("Test", 50, 20, 8)
    assert c.drive(0) == 0.0


def test_refuel_normal() -> None:
    c = Car("Test", 40, 10, 8)
    c.refuel(15)
    assert c.fuel_level == 25.0


def test_refuel_overflow() -> None:
    c = Car("Test", 40, 10, 8)
    c.refuel(50)
    assert c.fuel_level == 40.0


def test_empty_tank_range() -> None:
    c = Car("Test", 50, 0, 10)
    assert c.range_left() == 0.0
    assert c.drive(10) == 0.0


def test_invalid_tank_raises() -> None:
    try:
        Car("Bad", 0, 0, 10)
        assert False, "should raise"
    except ValueError:
        pass


def test_invalid_fuel_raises() -> None:
    try:
        Car("Bad", 50, 60, 10)
        assert False, "should raise"
    except ValueError:
        pass


def test_negative_refuel_raises() -> None:
    c = Car("Test", 50, 10, 8)
    try:
        c.refuel(-5)
        assert False, "should raise"
    except ValueError:
        pass


def test_negative_drive_raises() -> None:
    c = Car("Test", 50, 10, 8)
    try:
        c.drive(-10)
        assert False, "should raise"
    except ValueError:
        pass
