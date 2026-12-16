"""Тема 04 — Complex."""

import math

import pytest


REAL = (int, float)


class Complex:
    """Complex number."""

    def __init__(self, real: float, imag: float = 0):
        if not isinstance(real, REAL) or not isinstance(imag, REAL):
            raise ValueError("Parts must be numbers.")

        self.real = real
        self.imag = imag

    def __add__(self, other):
        other = self._convert(other)

        if other is None:
            return NotImplemented

        return Complex(self.real + other.real, self.imag + other.imag)

    __radd__ = __add__

    def __sub__(self, other):
        other = self._convert(other)

        if other is None:
            return NotImplemented

        return Complex(self.real - other.real, self.imag - other.imag)

    def __rsub__(self, other):
        other = self._convert(other)

        if other is None:
            return NotImplemented

        return other - self

    def __mul__(self, other):
        other = self._convert(other)

        if other is None:
            return NotImplemented

        real = self.real * other.real - self.imag * other.imag
        imag = self.real * other.imag + self.imag * other.real

        return Complex(real, imag)

    __rmul__ = __mul__

    def __abs__(self):
        return math.hypot(self.real, self.imag)

    def __eq__(self, other):
        other = self._convert(other)

        if other is None:
            return NotImplemented

        return (self.real, self.imag) == (other.real, other.imag)

    def __str__(self):
        sign = "-" if self.imag < 0 else "+"

        return f"{self.real} {sign} {abs(self.imag)}i"

    def __repr__(self):
        return f"Complex({self.real}, {self.imag})"

    def conjugate(self) -> "Complex":
        return Complex(self.real, -self.imag)

    @staticmethod
    def _convert(value) -> "Complex | None":
        if isinstance(value, Complex):
            return value

        if isinstance(value, REAL):
            return Complex(value)

        return None


def demo() -> None:
    # operations with real numbers
    number = Complex(1, 2)
    print('number + 2 == 2 + number == Complex(3, 2)', "->", number + 2 == 2 + number == Complex(3, 2))
    print('2 - number', "->", 2 - number)

    # multiply
    print('Complex(1, 2) * Complex(3, 4)', "->", Complex(1, 2) * Complex(3, 4))

    # abs and conjugate
    print('abs(Complex(3, 4))', "->", abs(Complex(3, 4)))
    print('Complex(3, 4).conjugate()', "->", Complex(3, 4).conjugate())


# --- тести ---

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


if __name__ == "__main__":
    demo()
