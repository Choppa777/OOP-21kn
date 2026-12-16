"""Тести до задачі 9.4."""

import pytest

from task_9_4 import RetryError, retry


def create_unstable(failures: int):
    calls = []

    def unstable():
        calls.append(1)

        if len(calls) <= failures:
            raise ConnectionError("No connection.")

        return "done"

    return unstable


def test_succeeds_after_failures():
    assert retry(create_unstable(2), 3, (ConnectionError,)) == "done"


def test_keeps_all_errors():
    with pytest.raises(RetryError) as info:
        retry(create_unstable(5), 3, (ConnectionError,))

    assert len(info.value.errors) == 3


def test_other_error_is_not_caught():
    with pytest.raises(ConnectionError):
        retry(create_unstable(1), 3, (ValueError,))
