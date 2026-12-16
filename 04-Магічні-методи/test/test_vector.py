"""Тести для Vector (тема 04)."""

import pytest

from vector import Vector


def test_add_and_subtract():
    assert Vector(1, 2) + Vector(3, 4) == Vector(4, 6)
    assert Vector(3, 4) - Vector(1, 2) == Vector(2, 2)


def test_multiply_from_both_sides():
    assert Vector(1, 2) * 3 == 3 * Vector(1, 2) == Vector(3, 6)


def test_neg_abs_and_dot():
    vector = Vector(3, 4)

    assert -vector == Vector(-3, -4)
    assert abs(vector) == 5
    assert vector.dot(Vector(1, 1)) == 7


def test_incorrect_type_fails():
    with pytest.raises(TypeError):
        Vector(1, 1) + 1
