"""Тести для Circle (тема 03)."""

import math

import pytest

from circle import Circle


def test_area_is_calculated_once():
    circle = Circle(1)

    assert circle.area == circle.area == math.pi
    assert circle.compute_count == 1


def test_new_radius_resets_cache():
    circle = Circle(1)
    first_area = circle.area

    circle.radius = 2

    assert circle.area == first_area * 4
    assert circle.compute_count == 2


def test_incorrect_radius_fails():
    with pytest.raises(ValueError):
        Circle(0)
