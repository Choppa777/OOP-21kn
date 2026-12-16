"""Тести для MathUtils (задача 2.4)."""

from math_utils import MathUtils


def test_gcd() -> None:
    assert MathUtils.gcd(48, 18) == 6
    assert MathUtils.gcd(17, 13) == 1
    assert MathUtils.gcd(0, 5) == 5


def test_gcd_negative() -> None:
    assert MathUtils.gcd(-48, 18) == 6


def test_is_prime() -> None:
    assert MathUtils.is_prime(2)
    assert MathUtils.is_prime(17)
    assert not MathUtils.is_prime(1)
    assert not MathUtils.is_prime(15)
    assert not MathUtils.is_prime(0)
    assert not MathUtils.is_prime(-3)


def test_factorial() -> None:
    assert MathUtils.factorial(0) == 1
    assert MathUtils.factorial(1) == 1
    assert MathUtils.factorial(5) == 120


def test_factorial_negative_raises() -> None:
    try:
        MathUtils.factorial(-1)
        assert False
    except ValueError:
        pass


def test_fibonacci() -> None:
    assert MathUtils.fibonacci(0) == 0
    assert MathUtils.fibonacci(1) == 1
    assert MathUtils.fibonacci(10) == 55


def test_fibonacci_negative_raises() -> None:
    try:
        MathUtils.fibonacci(-1)
        assert False
    except ValueError:
        pass
