"""Тести для Date (тема 02)."""

import pytest

from date import Date


def test_from_string():
    date = Date.from_string("2026-11-05")

    assert (date.year, date.month, date.day) == (2026, 11, 5)


@pytest.mark.parametrize("year, expected", [
    (2024, True), (2026, False), (1900, False), (2000, True),
])
def test_is_leap(year, expected):
    assert Date.is_leap(year) == expected


def test_days_in_february():
    assert Date(2024, 2, 1).days_in_month() == 29


@pytest.mark.parametrize("text", ["2026/01/01", "2026-02-30", "abc"])
def test_incorrect_string_fails(text):
    with pytest.raises(ValueError):
        Date.from_string(text)
