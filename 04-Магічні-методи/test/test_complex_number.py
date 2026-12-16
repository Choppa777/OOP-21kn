"""Тести для Complex (тема 04)."""

import pytest

from complex_number import Complex


def test_operations_with_real_numbers():
    number = Complex(1, 2)

    assert number + 2 == 2 + number == Complex(3, 2)
    assert 2 - number == Complex(1, -2)


def test_multiply():
    assert Complex(1, 2) * Complex(3, 4) == Complex(-5, 10)


def test_abs_and_conjugate():
    assert abs(Complex(3, 4)) == 5
    assert Complex(3, 4).conjugate() == Complex(3, -4)


def test_incorrect_type_fails():
    with pytest.raises(TypeError):
        Complex(1) + "1"
