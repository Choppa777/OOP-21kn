"""Тести для Rectangle (тема 03)."""

import pytest

from rectangle import Rectangle


def test_area_and_perimeter():
    rectangle = Rectangle(2, 5)

    assert rectangle.area == 10
    assert rectangle.perimeter == 14


def test_area_changes_with_width():
    rectangle = Rectangle(2, 5)

    rectangle.width = 4

    assert rectangle.area == 20


@pytest.mark.parametrize("width, height", [(0, 1), (1, -1)])
def test_incorrect_sides_fail(width, height):
    with pytest.raises(ValueError):
        Rectangle(width, height)
