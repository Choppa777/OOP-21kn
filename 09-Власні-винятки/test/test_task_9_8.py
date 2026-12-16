"""Тести до задачі 9.8."""

import pytest

from task_9_8 import InvariantError, Interval


def test_shift_and_widen():
    interval = Interval(1, 3)

    interval.shift(1)
    interval.widen(2)

    assert (interval.lo, interval.hi) == (0, 6)


@pytest.mark.parametrize("method, value", [("set_lo", 10), ("widen", -5)])
def test_object_is_not_changed_on_error(method, value):
    interval = Interval(1, 3)

    with pytest.raises(InvariantError):
        getattr(interval, method)(value)

    assert (interval.lo, interval.hi) == (1, 3)


def test_incorrect_interval_fails():
    with pytest.raises(InvariantError):
        Interval(2, 1)
