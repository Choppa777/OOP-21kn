"""Тести до задачі 6.8."""

import pytest

from task_6_8 import Box, largest, TypedList


def test_largest_with_key():
    assert largest(["aaa", "b"], key=len) == "aaa"


def test_largest_custom_class():
    big = Box(10)

    assert largest([Box(1), big]) is big


def test_typed_list_accepts_type():
    numbers = TypedList(int)

    numbers.append(1)

    assert numbers[0] == 1
    assert len(numbers) == 1


def test_typed_list_rejects_other_type():
    with pytest.raises(TypeError):
        TypedList(int).append("1")
