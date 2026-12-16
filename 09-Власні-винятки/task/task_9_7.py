"""Задача 9.7 — AppError, ContractError, requires, ensures, isqrt…"""

import math
from functools import wraps

import pytest


class AppError(Exception):
    """Base error of the application."""


class ContractError(AppError):
    """A condition of a function is broken."""

    def __init__(self, message: str):
        """Remember the message."""
        super().__init__(message)
        self.message = message


def requires(pred, msg: str):
    """Check a condition for arguments before the call."""
    def decorator(fn):
        """Wrap the function."""
        @wraps(fn)
        def wrapper(*args):
            """Check arguments and call the function."""
            if not pred(*args):
                raise ContractError(msg)

            return fn(*args)

        return wrapper

    return decorator


def ensures(pred, msg: str):
    """Check a condition for the result after the call."""
    def decorator(fn):
        """Wrap the function."""
        @wraps(fn)
        def wrapper(*args):
            """Call the function and check the result."""
            result = fn(*args)

            if not pred(result, *args):
                raise ContractError(msg)

            return result

        return wrapper

    return decorator


@requires(lambda n: n >= 0, "n can't be negative")
@ensures(lambda r, n: r ** 2 <= n < (r + 1) ** 2, "incorrect square root")
def isqrt(n: int) -> int:
    """Return the integer square root."""
    return math.isqrt(n)


class Stack:
    """Stack with a contract on pop()."""

    def __init__(self):
        """Create an empty stack."""
        self._items = []

    def push(self, item):
        """Add an item."""
        self._items.append(item)

    def size(self) -> int:
        """Return number of items."""
        return len(self._items)

    @requires(lambda stack: stack.size() > 0, "stack is empty")
    def pop(self):
        """Remove and return the last item."""
        return self._items.pop()


def demo() -> None:
    print("Демо відсутнє: поведінку див. у тестах нижче.")


# --- тести ---

@pytest.mark.parametrize("n, root", [(0, 0), (15, 3), (16, 4)])
def test_isqrt(n, root):
    assert isqrt(n) == root


def test_negative_number_breaks_contract():
    with pytest.raises(ContractError):
        isqrt(-1)


def test_pop_empty_stack_breaks_contract():
    with pytest.raises(ContractError):
        Stack().pop()


def test_ensures_checks_result():
    @ensures(lambda result: result > 0, "result must be positive")
    def zero():
        return 0

    with pytest.raises(ContractError):
        zero()


if __name__ == "__main__":
    demo()
