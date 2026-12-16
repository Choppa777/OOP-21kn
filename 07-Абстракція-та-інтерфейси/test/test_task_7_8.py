"""Тести до задачі 7.8."""

from collections.abc import Sequence

import pytest

from task_7_8 import Countdown


def test_cannot_create_sequence():
    with pytest.raises(TypeError):
        Sequence()


def test_iteration():
    assert list(Countdown(3)) == [3, 2, 1, 0]


def test_in_index_and_count():
    countdown = Countdown(3)

    assert 2 in countdown
    assert countdown.index(2) == 1
    assert countdown.count(5) == 0


def test_negative_number_fails():
    with pytest.raises(ValueError):
        Countdown(-1)
