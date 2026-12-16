"""Тести до задачі 5.9."""

import pytest

from task_5_9 import CountingStack, LimitedStack, Stack, StackOverflowError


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
