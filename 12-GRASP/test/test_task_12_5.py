"""Тести до задачі 12.5."""

from task_12_5 import Calendar, Stats, TextTools


def test_stats():
    assert Stats().average([1, 2, 6]) == 3
    assert Stats().median([1, 2, 6]) == 2


def test_text_tools():
    assert TextTools().slugify("Hello, OOP World!") == "hello-oop-world"
    assert TextTools().word_count(" one  two ") == 2


def test_calendar():
    assert Calendar().is_leap(2024)
    assert Calendar().days_in_month(2026, 2) == 28
