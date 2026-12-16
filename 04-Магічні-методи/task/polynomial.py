"""Тема 04 — Polynomial."""

from itertools import zip_longest

import pytest


class Polynomial:
    """Polynomial with coefficients starting from a0."""

    def __init__(self, coefficients: list[float]):
        if not coefficients:
            raise ValueError("Coefficients can't be empty.")

        values = list(coefficients)
        while len(values) > 1 and values[-1] == 0:
            values.pop()

        self._coefficients = tuple(values)

    @property
    def degree(self) -> int:
        return len(self._coefficients) - 1

    def __add__(self, other):
        if not isinstance(other, Polynomial):
            return NotImplemented

        pairs = zip_longest(self._coefficients, other._coefficients,
                            fillvalue=0)

        return Polynomial([first + second for first, second in pairs])

    def __mul__(self, other):
        if not isinstance(other, Polynomial):
            return NotImplemented

        result = [0] * (self.degree + other.degree + 1)

        for i, first in enumerate(self._coefficients):
            for j, second in enumerate(other._coefficients):
                result[i + j] += first * second

        return Polynomial(result)

    def __call__(self, x: float) -> float:
        return sum(value * x ** power
                   for power, value in enumerate(self._coefficients))

    def __eq__(self, other):
        if not isinstance(other, Polynomial):
            return NotImplemented

        return self._coefficients == other._coefficients

    def __str__(self):
        terms = [self._format_term(value, power)
                 for power, value in enumerate(self._coefficients)
                 if value != 0]

        return " + ".join(terms).replace("+ -", "- ") or "0"

    def __repr__(self):
        return f"Polynomial({list(self._coefficients)})"

    @staticmethod
    def _format_term(value: float, power: int) -> str:
        if power == 0:
            return str(value)

        variable = "x" if power == 1 else f"x^{power}"
        prefixes = {1: "", -1: "-"}

        return f"{prefixes.get(value, value)}{variable}"


def demo() -> None:
    # str and degree
    polynomial = Polynomial([1, 0, 2])
    print('str(polynomial)', "->", str(polynomial))
    print('polynomial.degree', "->", polynomial.degree)

    # add and multiply
    first = Polynomial([1, 1])
    second = Polynomial([-1, 1])
    print('first + second', "->", first + second)
    print('first * second', "->", first * second)

    # call
    print('Polynomial([1, 0, 2])(3)', "->", Polynomial([1, 0, 2])(3))


# --- тести ---

def test_str_and_degree():
    polynomial = Polynomial([1, 0, 2])

    assert str(polynomial) == "1 + 2x^2"
    assert polynomial.degree == 2


def test_add_and_multiply():
    first = Polynomial([1, 1])
    second = Polynomial([-1, 1])

    assert first + second == Polynomial([0, 2])
    assert first * second == Polynomial([-1, 0, 1])


def test_call():
    assert Polynomial([1, 0, 2])(3) == 19


def test_empty_coefficients_fail():
    with pytest.raises(ValueError):
        Polynomial([])


if __name__ == "__main__":
    demo()
