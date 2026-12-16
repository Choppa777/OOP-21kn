"""Тема 02 — Date."""

import re

import pytest


class Date:
    """Calendar date."""

    DATE_PATTERN = re.compile(r"(\d{4})-(\d{2})-(\d{2})")
    MONTH_DAYS = (31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31)

    def __init__(self, year: int, month: int, day: int):
        """Create a date and check that it exists."""
        if year < 1 or month < 1 or month > 12:
            raise ValueError("Incorrect year or month.")

        self.year = year
        self.month = month

        if day < 1 or day > self.days_in_month():
            raise ValueError("Incorrect day.")

        self.day = day

    @classmethod
    def from_string(cls, text: str) -> "Date":
        """Create a date from a string in format YYYY-MM-DD."""
        match = cls.DATE_PATTERN.fullmatch(text)

        if match is None:
            raise ValueError("Date must be in format YYYY-MM-DD.")

        year, month, day = map(int, match.groups())

        return cls(year, month, day)

    @staticmethod
    def is_leap(year: int) -> bool:
        """Check whether the year is a leap year."""
        return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)

    def days_in_month(self) -> int:
        """Return number of days in the month of this date."""
        if self.month == 2 and self.is_leap(self.year):
            return 29

        return self.MONTH_DAYS[self.month - 1]


def demo() -> None:
    # from string
    date = Date.from_string('2026-11-05')
    print('(date.year, date.month, date.day)', "->", (date.year, date.month, date.day))

    # days in february
    print('Date(2024, 2, 1).days_in_month()', "->", Date(2024, 2, 1).days_in_month())


# --- тести ---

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


if __name__ == "__main__":
    demo()
