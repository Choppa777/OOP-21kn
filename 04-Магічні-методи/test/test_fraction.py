"""Тести для Fraction (тема 04)."""

import pytest

from fraction import Fraction


def test_fraction_is_reduced():
    assert str(Fraction(4, -8)) == "-1/2"


def test_arithmetic():
    half = Fraction(1, 2)
    third = Fraction(1, 3)

    assert half + third == Fraction(5, 6)
    assert half - third == Fraction(1, 6)
    assert half * third == Fraction(1, 6)
    assert half / third == Fraction(3, 2)


def test_comparison_and_float():
    assert Fraction(1, 3) < Fraction(1, 2)
    assert Fraction(1, 2) >= Fraction(1, 3)
    assert float(Fraction(1, 4)) == 0.25


def test_zero_denominator_fails():
    with pytest.raises(ValueError):
        Fraction(1, 0)
