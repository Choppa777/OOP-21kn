"""Задача 5.9 — Stack, CountingStack, StackOverflowError, LimitedStack."""

import pytest


class Stack:
    """Last in, first out collection."""

    def __init__(self):
        self._items = []

    def push(self, item):
        self._items.append(item)

    def pop(self):
        if not self._items:
            raise IndexError("Stack is empty.")

        return self._items.pop()

    def size(self) -> int:
        return len(self._items)


class CountingStack(Stack):
    """Stack that counts push() calls."""

    def __init__(self):
        super().__init__()
        self.push_count = 0

    def push(self, item):
        super().push(item)
        self.push_count += 1


class StackOverflowError(Exception):
    """Raised when a limited stack is full."""


class LimitedStack(Stack):
    """Stack with a maximum size."""

    def __init__(self, max_size: int):
        super().__init__()

        if max_size <= 0:
            raise ValueError("Max size must be positive.")

        self.max_size = max_size

    def push(self, item):
        if self.size() >= self.max_size:
            raise StackOverflowError("Stack is full.")

        super().push(item)


def demo() -> None:
    # counting stack
    stack = CountingStack()
    stack.push(1)
    stack.push(2)
    stack.pop()
    print('stack.push_count', "->", stack.push_count)

    # limited stack is stack
    print('isinstance(LimitedStack(1), Stack)', "->", isinstance(LimitedStack(1), Stack))


# --- тести ---

def test_limited_stack_overflow():
    stack = LimitedStack(1)
    stack.push(1)

    with pytest.raises(StackOverflowError):
        stack.push(2)


def test_counting_stack():
    stack = CountingStack()
    stack.push(1)
    stack.push(2)
    stack.pop()

    assert stack.push_count == 2


def test_limited_stack_is_stack():
    assert isinstance(LimitedStack(1), Stack)


def test_pop_empty_fails():
    with pytest.raises(IndexError):
        Stack().pop()


if __name__ == "__main__":
    demo()
