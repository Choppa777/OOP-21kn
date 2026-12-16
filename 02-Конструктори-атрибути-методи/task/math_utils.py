"""Тема 02 — MathUtils."""

import pytest


class MathUtils:
    """Set of math functions."""

    @staticmethod
    def gcd(a: int, b: int) -> int:
        """Return the greatest common divisor."""
        while b != 0:
            a, b = b, a % b

        return abs(a)

    @staticmethod
    def is_prime(n: int) -> bool:
        """Check whether the number is prime."""
        if n < 2:
            return False

        for divisor in range(2, int(n ** 0.5) + 1):
            if n % divisor == 0:
                return False

        return True

    @staticmethod
    def factorial(n: int) -> int:
        """Return n!."""
        if n < 0:
            raise ValueError("Number can't be negative.")

        result = 1
        for number in range(2, n + 1):
            result *= number

        return result

    @staticmethod
    def fibonacci(n: int) -> int:
        """Return the n-th Fibonacci number, starting from 0."""
        if n < 0:
            raise ValueError("Number can't be negative.")

        current, following = 0, 1
        for _ in range(n):
            current, following = following, current + following

        return current


def demo() -> None:
    # gcd
    print('MathUtils.gcd(48, 18)', "->", MathUtils.gcd(48, 18))

    # factorial
    print('MathUtils.factorial(0)', "->", MathUtils.factorial(0))
    print('MathUtils.factorial(5)', "->", MathUtils.factorial(5))

    # fibonacci
    print('MathUtils.fibonacci(0)', "->", MathUtils.fibonacci(0))
    print('MathUtils.fibonacci(10)', "->", MathUtils.fibonacci(10))


# --- тести ---

def test_gcd():
    assert MathUtils.gcd(48, 18) == 6


@pytest.mark.parametrize("number, expected", [
    (1, False), (2, True), (9, False), (13, True),
])
def test_is_prime(number, expected):
    assert MathUtils.is_prime(number) == expected


def test_factorial():
    assert MathUtils.factorial(0) == 1
    assert MathUtils.factorial(5) == 120


def test_fibonacci():
    assert MathUtils.fibonacci(0) == 0
    assert MathUtils.fibonacci(10) == 55


if __name__ == "__main__":
    demo()
