"""Тести до задачі 9.9."""

import pytest

from task_9_9 import UnwrapError, parse_int, safe_div


def test_map_changes_value():
    assert parse_int("5").map(lambda x: x * 2).unwrap() == 10


def test_unwrap_error_fails():
    with pytest.raises(UnwrapError):
        safe_div(1, 0).unwrap()


def test_unwrap_or():
    assert parse_int("abc").unwrap_or(0) == 0
    assert safe_div(6, 3).unwrap_or(0) == 2


def test_map_keeps_error():
    assert not safe_div(1, 0).map(lambda x: x * 2).is_ok()
