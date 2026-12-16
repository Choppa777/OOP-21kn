"""Тема 04 — Vector."""

import math

import pytest


NUMBER = (int, float)


class Vector:
    """2D vector."""

    def __init__(self, x: float, y: float):
        if not isinstance(x, NUMBER) or not isinstance(y, NUMBER):
            raise ValueError("Coordinates must be numbers.")

        self.x = x
        self.y = y

    def __add__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented

        return Vector(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented

        return self + (-other)

    def __mul__(self, number):
        if not isinstance(number, NUMBER):
            return NotImplemented

        return Vector(self.x * number, self.y * number)

    __rmul__ = __mul__

    def __neg__(self):
        return Vector(-self.x, -self.y)

    def __abs__(self):
        return math.hypot(self.x, self.y)

    def __eq__(self, other):
        if not isinstance(other, Vector):
            return NotImplemented

        return (self.x, self.y) == (other.x, other.y)

    def __str__(self):
        return f"({self.x}, {self.y})"

    def __repr__(self):
        return f"Vector({self.x}, {self.y})"

    def dot(self, other: "Vector") -> float:
        return self.x * other.x + self.y * other.y


def demo() -> None:
    # add and subtract
    print('Vector(1, 2) + Vector(3, 4)', "->", Vector(1, 2) + Vector(3, 4))
    print('Vector(3, 4) - Vector(1, 2)', "->", Vector(3, 4) - Vector(1, 2))

    # multiply from both sides
    print('Vector(1, 2) * 3 == 3 * Vector(1, 2) == Vector(3, 6)', "->", Vector(1, 2) * 3 == 3 * Vector(1, 2) == Vector(3, 6))

    # neg abs and dot
    vector = Vector(3, 4)
    print('-vector', "->", -vector)
    print('abs(vector)', "->", abs(vector))
    print('vector.dot(Vector(1, 1))', "->", vector.dot(Vector(1, 1)))


# --- тести ---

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


if __name__ == "__main__":
    demo()
