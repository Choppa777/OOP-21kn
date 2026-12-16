"""Задача 9.9 — ResultError, UnwrapError, Result, safe_div, parse_int."""

import pytest


class ResultError(Exception):
    """Base error of results."""


class UnwrapError(ResultError):
    """unwrap() was called on an error result."""

    def __init__(self, error):
        """Remember the error of the result."""
        super().__init__(f"Result has an error: {error}")
        self.error = error


class Result:
    """Either a value or an error."""

    def __init__(self, value, error, is_success: bool):
        """Use ok() or err() instead of the constructor."""
        self._value = value
        self._error = error
        self._is_success = is_success

    @classmethod
    def ok(cls, value) -> "Result":
        """Create a successful result."""
        return cls(value, None, True)

    @classmethod
    def err(cls, error) -> "Result":
        """Create a failed result."""
        return cls(None, error, False)

    def is_ok(self) -> bool:
        """Check whether the result is successful."""
        return self._is_success

    def map(self, fn) -> "Result":
        """Apply fn to the value. Errors stay as they are."""
        if not self.is_ok():
            return self

        return Result.ok(fn(self._value))

    def unwrap(self):
        """Return the value or raise UnwrapError."""
        if not self.is_ok():
            raise UnwrapError(self._error)

        return self._value

    def unwrap_or(self, default):
        """Return the value or the default."""
        return self._value if self.is_ok() else default


def safe_div(a: float, b: float) -> Result:
    """Divide a by b."""
    if b == 0:
        return Result.err("division by zero")

    return Result.ok(a / b)


def parse_int(s: str) -> Result:
    """Convert a string to an integer."""
    try:
        return Result.ok(int(s))
    except ValueError:
        return Result.err(f"not a number: {s}")


def demo() -> None:
    # map changes value
    print("parse_int('5').map(lambda x: x * 2).unwrap()", "->", parse_int('5').map(lambda x: x * 2).unwrap())

    # unwrap or
    print("parse_int('abc').unwrap_or(0)", "->", parse_int('abc').unwrap_or(0))
    print('safe_div(6, 3).unwrap_or(0)', "->", safe_div(6, 3).unwrap_or(0))

    # map keeps error
    print('safe_div(1, 0).map(lambda x: x * 2).is_ok()', "->", safe_div(1, 0).map(lambda x: x * 2).is_ok())


# --- тести ---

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


if __name__ == "__main__":
    demo()
