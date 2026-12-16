"""Тема 04 — Money."""

from functools import total_ordering

import pytest


@total_ordering
class Money:
    """Amount of money in kopiykas with a currency."""

    def __init__(self, kopiykas: int, currency: str = "UAH"):
        if not isinstance(kopiykas, int) or not currency:
            raise ValueError("Incorrect amount or currency.")

        self.kopiykas = kopiykas
        self.currency = currency

    def __add__(self, other):
        if not isinstance(other, Money):
            return NotImplemented

        self._check_currency(other)

        return Money(self.kopiykas + other.kopiykas, self.currency)

    def __radd__(self, other):
        # sum() starts adding from 0
        if other == 0:
            return Money(self.kopiykas, self.currency)

        return NotImplemented

    def __sub__(self, other):
        if not isinstance(other, Money):
            return NotImplemented

        self._check_currency(other)

        return Money(self.kopiykas - other.kopiykas, self.currency)

    def __mul__(self, number):
        if not isinstance(number, (int, float)):
            return NotImplemented

        return Money(round(self.kopiykas * number), self.currency)

    __rmul__ = __mul__

    def __eq__(self, other):
        if not isinstance(other, Money):
            return NotImplemented

        return (self.kopiykas, self.currency) == (
            other.kopiykas, other.currency)

    def __lt__(self, other):
        if not isinstance(other, Money):
            return NotImplemented

        self._check_currency(other)

        return self.kopiykas < other.kopiykas

    def __hash__(self):
        return hash((self.kopiykas, self.currency))

    def __bool__(self):
        return self.kopiykas != 0

    def __str__(self):
        return f"{self.kopiykas / 100:.2f} {self.currency}"

    def __repr__(self):
        return f"Money({self.kopiykas}, '{self.currency}')"

    def _check_currency(self, other: "Money"):
        if self.currency != other.currency:
            raise ValueError("Currencies are different.")


def demo() -> None:
    # sum of list
    print('sum([Money(100), Money(250)])', "->", sum([Money(100), Money(250)]))

    # subtract multiply and compare
    print('Money(300) - Money(100)', "->", Money(300) - Money(100))
    print('Money(100) * 3', "->", Money(100) * 3)
    print('Money(100)', "->", Money(100))

    # bool
    print('Money(1)', "->", Money(1))
    print('Money(0)', "->", Money(0))


# --- тести ---

def test_sum_of_list():
    assert sum([Money(100), Money(250)]) == Money(350)


def test_subtract_multiply_and_compare():
    assert Money(300) - Money(100) == Money(200)
    assert Money(100) * 3 == Money(300)
    assert Money(100) < Money(200)


def test_bool():
    assert Money(1)
    assert not Money(0)


def test_different_currencies_fail():
    with pytest.raises(ValueError):
        Money(1, "UAH") + Money(1, "USD")


if __name__ == "__main__":
    demo()
