"""Тести для Date (задача 2.3)."""

from date import Date


def test_create() -> None:
    d = Date(2024, 3, 15)
    assert d.year == 2024 and d.month == 3 and d.day == 15


def test_from_string() -> None:
    d = Date.from_string("2023-12-31")
    assert d.year == 2023 and d.month == 12 and d.day == 31


def test_is_leap() -> None:
    assert Date.is_leap(2024)
    assert Date.is_leap(2000)
    assert not Date.is_leap(1900)
    assert not Date.is_leap(2023)


def test_days_in_month_regular() -> None:
    assert Date(2023, 1, 1).days_in_month() == 31
    assert Date(2023, 4, 1).days_in_month() == 30


def test_days_in_month_feb_leap() -> None:
    assert Date(2024, 2, 1).days_in_month() == 29
    assert Date(2023, 2, 1).days_in_month() == 28


def test_invalid_month_raises() -> None:
    try:
        Date(2024, 13, 1)
        assert False
    except ValueError:
        pass


def test_invalid_day_raises() -> None:
    try:
        Date(2023, 2, 29)
        assert False
    except ValueError:
        pass


def test_leap_day_ok() -> None:
    d = Date(2024, 2, 29)
    assert d.day == 29
