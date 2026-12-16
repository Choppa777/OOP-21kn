"""Тести до задачі 6.1."""

import math

import pytest

from task_6_1 import Circle, Rectangle, largest, sort_by_area, total_area, Triangle


def test_total_area():
    shapes = [Rectangle(2, 3), Triangle(3, 4, 5)]

    assert total_area(shapes) == 12


def test_largest_and_sort():
    small = Circle(1)
    big = Rectangle(10, 10)

    assert largest([small, big]) is big
    assert sort_by_area([big, small]) == [small, big]


def test_circle_perimeter():
    assert Circle(1).perimeter() == 2 * math.pi


def test_incorrect_triangle_fails():
    with pytest.raises(ValueError):
        Triangle(1, 2, 3)
