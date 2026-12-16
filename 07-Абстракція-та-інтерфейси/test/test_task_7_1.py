"""Тести до задачі 7.1."""

import pytest

from task_7_1 import Circle, Rect, Shape


def test_cannot_create_shape():
    with pytest.raises(TypeError):
        Shape()


def test_rect():
    assert Rect(2, 3).area() == 6
    assert Rect(2, 3).perimeter() == 10


def test_describe():
    assert Circle(1).describe() == "Circle: area 3.14, perimeter 6.28"
