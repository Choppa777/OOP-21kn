"""Задача 7.1 — Shape, Circle, Rect."""

import math
from abc import ABC, abstractmethod

import pytest


class Shape(ABC):
    """Abstract shape."""

    @abstractmethod
    def area(self) -> float:
        pass

    @abstractmethod
    def perimeter(self) -> float:
        pass

    def describe(self) -> str:
        return (f"{type(self).__name__}: area {self.area():.2f}, "
                f"perimeter {self.perimeter():.2f}")


class Circle(Shape):
    """Circle."""

    def __init__(self, radius: float):
        self.radius = radius

    def area(self) -> float:
        return math.pi * self.radius ** 2

    def perimeter(self) -> float:
        return 2 * math.pi * self.radius


class Rect(Shape):
    """Rectangle."""

    def __init__(self, width: float, height: float):
        self.width = width
        self.height = height

    def area(self) -> float:
        return self.width * self.height

    def perimeter(self) -> float:
        return 2 * (self.width + self.height)


def demo() -> None:
    # rect
    print('Rect(2, 3).area()', "->", Rect(2, 3).area())
    print('Rect(2, 3).perimeter()', "->", Rect(2, 3).perimeter())

    # describe
    print('Circle(1).describe()', "->", Circle(1).describe())


# --- тести ---

def test_cannot_create_shape():
    with pytest.raises(TypeError):
        Shape()


def test_rect():
    assert Rect(2, 3).area() == 6
    assert Rect(2, 3).perimeter() == 10


def test_describe():
    assert Circle(1).describe() == "Circle: area 3.14, perimeter 6.28"


if __name__ == "__main__":
    demo()
