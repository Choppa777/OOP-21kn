"""Тести до задачі 5.4."""

import pytest

from task_5_4 import Rectangle, Shape, Square


def test_rectangle_area():
    assert Rectangle(2, 3).area() == 6


def test_square_area():
    assert Square(3).area() == 9


def test_square_is_rectangle_and_shape():
    square = Square(1)

    assert isinstance(square, Rectangle)
    assert isinstance(square, Shape)


def test_incorrect_side_fails():
    with pytest.raises(ValueError):
        Square(0)
