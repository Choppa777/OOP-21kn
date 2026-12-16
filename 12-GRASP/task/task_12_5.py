"""Задача 12.5 — Calendar, Stats, TextTools."""

import calendar
import re
from statistics import mean, median


class Calendar:
    """High Cohesion: answers questions about dates."""

    def is_leap(self, year: int) -> bool:
        """Check whether the year is a leap year."""
        return calendar.isleap(year)

    def days_in_month(self, year: int, month: int) -> int:
        """Return number of days in the month."""
        return calendar.monthrange(year, month)[1]


class Stats:
    """High Cohesion: calculates statistics of numbers."""

    def average(self, numbers: list[float]) -> float:
        """Return the average value."""
        return mean(numbers)

    def median(self, numbers: list[float]) -> float:
        """Return the median value."""
        return median(numbers)


class TextTools:
    """High Cohesion: processes text."""

    def slugify(self, text: str) -> str:
        """Turn a title into a part of URL."""
        words = re.findall(r"\w+", text.lower())

        return "-".join(words)

    def word_count(self, text: str) -> int:
        """Return number of words."""
        return len(text.split())


def demo() -> None:
    # stats
    print('Stats().average([1, 2, 6])', "->", Stats().average([1, 2, 6]))
    print('Stats().median([1, 2, 6])', "->", Stats().median([1, 2, 6]))

    # text tools
    print("TextTools().slugify('Hello, OOP World!')", "->", TextTools().slugify('Hello, OOP World!'))
    print("TextTools().word_count(' one  two ')", "->", TextTools().word_count(' one  two '))

    # calendar
    print('Calendar().is_leap(2024)', "->", Calendar().is_leap(2024))
    print('Calendar().days_in_month(2026, 2)', "->", Calendar().days_in_month(2026, 2))


# --- тести ---

def test_stats():
    assert Stats().average([1, 2, 6]) == 3
    assert Stats().median([1, 2, 6]) == 2


def test_text_tools():
    assert TextTools().slugify("Hello, OOP World!") == "hello-oop-world"
    assert TextTools().word_count(" one  two ") == 2


def test_calendar():
    assert Calendar().is_leap(2024)
    assert Calendar().days_in_month(2026, 2) == 28


if __name__ == "__main__":
    demo()
