"""Тести для Matrix (тема 04)."""

import pytest

from matrix import Matrix


def test_add():
    matrix = Matrix([[1, 2], [3, 4]])

    assert matrix + matrix == Matrix([[2, 4], [6, 8]])


def test_multiply():
    matrix = Matrix([[1, 2], [3, 4]])

    assert 2 * matrix == matrix * 2 == Matrix([[2, 4], [6, 8]])
    assert matrix * Matrix([[5], [6]]) == Matrix([[17], [39]])


def test_get_item():
    assert Matrix([[1, 2], [3, 4]])[1, 0] == 3


def test_different_sizes_fail():
    with pytest.raises(ValueError):
        Matrix([[1]]) + Matrix([[1, 2]])
