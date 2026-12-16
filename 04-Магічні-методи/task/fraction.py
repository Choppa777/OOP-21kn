"""Тема 04 — Fraction."""

import math
from functools import total_ordering

import pytest


@total_ordering
class Fraction:
    """Fraction that is always reduced."""

    def __init__(self, numerator: int, denominator: int = 1):
        if denominator == 0:
            raise ValueError("Denominator can't be zero.")

        if denominator < 0:
            numerator, denominator = -numerator, -denominator

        divisor = math.gcd(numerator, denominator)
        self.numerator = numerator // divisor
        self.denominator = denominator // divisor

    def __add__(self, other):
        if not isinstance(other, Fraction):
            return NotImplemented

        top = (self.numerator * other.denominator
               + other.numerator * self.denominator)

        return Fraction(top, self.denominator * other.denominator)

    def __sub__(self, other):
        if not isinstance(other, Fraction):
            return NotImplemented

        return self + Fraction(-other.numerator, other.denominator)

    def __mul__(self, other):
        if not isinstance(other, Fraction):
            return NotImplemented

        return Fraction(self.numerator * other.numerator,
                        self.denominator * other.denominator)

    def __truediv__(self, other):
        if not isinstance(other, Fraction):
            return NotImplemented

        if other.numerator == 0:
            raise ZeroDivisionError("Can't divide by zero fraction.")

        return self * Fraction(other.denominator, other.numerator)

    def __eq__(self, other):
        if not isinstance(other, Fraction):
            return NotImplemented

        return (self.numerator, self.denominator) == (
            other.numerator, other.denominator)

    def __lt__(self, other):
        if not isinstance(other, Fraction):
            return NotImplemented

        return (self.numerator * other.denominator
                < other.numerator * self.denominator)

    def __hash__(self):
        return hash((self.numerator, self.denominator))

    def __float__(self):
        return self.numerator / self.denominator

    def __str__(self):
        return f"{self.numerator}/{self.denominator}"

    def __repr__(self):
        return f"Fraction({self.numerator}, {self.denominator})"


def demo() -> None:
    # fraction is reduced
    print('str(Fraction(4, -8))', "->", str(Fraction(4, -8)))

    # arithmetic
    half = Fraction(1, 2)
    third = Fraction(1, 3)
    print('half + third', "->", half + third)
    print('half - third', "->", half - third)
    print('half * third', "->", half * third)
    print('half / third', "->", half / third)

    # comparison and float
    print('Fraction(1, 3)', "->", Fraction(1, 3))
    print('Fraction(1, 2)', "->", Fraction(1, 2))
    print('float(Fraction(1, 4))', "->", float(Fraction(1, 4)))


# --- тести ---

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


if __name__ == "__main__":
    demo()
