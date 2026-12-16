"""Тести для Time (тема 04)."""

import pytest

from time_value import Time


def test_time_is_normalized():
    assert str(Time(0, 61, 61)) == "01:02:01"


def test_subtract_does_not_go_below_zero():
    assert Time(0, 1) - Time(1) == Time()


def test_add_compare_and_hash():
    assert Time(0, 30) + Time(0, 30) == Time(1)
    assert Time(1) > Time(0, 59)
    assert hash(Time(0, 60)) == hash(Time(1))


def test_negative_time_fails():
    with pytest.raises(ValueError):
        Time(-1)
