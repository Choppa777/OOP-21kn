"""Задача 9.4 — AppError, RetryError, retry."""

import pytest


class AppError(Exception):
    """Base error of the application."""


class RetryError(AppError):
    """All attempts failed."""

    def __init__(self, errors: list[Exception]):
        """Remember errors of all attempts."""
        super().__init__(f"Failed after {len(errors)} attempts.")
        self.errors = errors


def retry(fn, attempts: int, exceptions: tuple):
    """Call fn until it succeeds or attempts are over."""
    if attempts < 1:
        raise ValueError("Attempts must be positive.")

    errors = []

    for _ in range(attempts):
        try:
            return fn()
        except exceptions as error:
            errors.append(error)

    raise RetryError(errors) from errors[-1]


def demo() -> None:
    # succeeds after failures
    print('retry(create_unstable(2), 3, (ConnectionError,))', "->", retry(create_unstable(2), 3, (ConnectionError,)))


# --- тести ---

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


if __name__ == "__main__":
    demo()
