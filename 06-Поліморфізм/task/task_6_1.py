"""Задача 6.1 — Shape, Circle, Rectangle, total_area, largest…"""

import math
from abc import ABC, abstractmethod

import pytest


class Shape(ABC):
    """Base shape."""

    @abstractmethod
    def area(self) -> float:
        """Return area of the shape."""

    @abstractmethod
    def perimeter(self) -> float:
        """Return perimeter of the shape."""


class Circle(Shape):
    """Circle with a radius."""

    def __init__(self, radius: float):
        """Create a circle."""
        if radius <= 0:
            raise ValueError("Radius must be positive.")

        self.radius = radius

    def area(self) -> float:
        """Return area of the circle."""
        return math.pi * self.radius ** 2

    def perimeter(self) -> float:
        """Return length of the circle."""
        return 2 * math.pi * self.radius


class Rectangle(Shape):
    """Rectangle with two sides."""

    def __init__(self, width: float, height: float):
        """Create a rectangle."""
        if width <= 0 or height <= 0:
            raise ValueError("Sides must be positive.")

        self.width = width
        self.height = height

    def area(self) -> float:
        """Return area of the rectangle."""
        return self.width * self.height

    def perimeter(self) -> float:
        """Return perimeter of the rectangle."""
        return 2 * (self.width + self.height)


def total_area(shapes: list[Shape]) -> float:
    """Return sum of all areas."""
    return sum(shape.area() for shape in shapes)


def largest(shapes: list[Shape]) -> Shape:
    """Return the shape with the biggest area."""
    return max(shapes, key=lambda shape: shape.area())


def sort_by_area(shapes: list[Shape]) -> list[Shape]:
    """Return shapes sorted from the smallest area."""
    return sorted(shapes, key=lambda shape: shape.area())


class Triangle(Shape):
    """Triangle with three sides."""

    def __init__(self, a: float, b: float, c: float):
        """Create a triangle if such sides can form it."""
        if min(a, b, c) <= 0 or 2 * max(a, b, c) >= a + b + c:
            raise ValueError("Such triangle doesn't exist.")

        self.sides = (a, b, c)

    def area(self) -> float:
        """Return area using Heron's formula."""
        half = self.perimeter() / 2

        return math.sqrt(
            half * math.prod(half - side for side in self.sides))

    def perimeter(self) -> float:
        """Return sum of the sides."""
        return sum(self.sides)


def demo() -> None:
    # total area
    shapes = [Rectangle(2, 3), Triangle(3, 4, 5)]
    print('total_area(shapes)', "->", total_area(shapes))

    # largest and sort
    small = Circle(1)
    big = Rectangle(10, 10)
    print('largest([small, big])', "->", largest([small, big]))
    print('sort_by_area([big, small])', "->", sort_by_area([big, small]))

    # circle perimeter
    print('Circle(1).perimeter()', "->", Circle(1).perimeter())


# --- тести ---

def test_total_area():
    shapes = [Rectangle(2, 3), Triangle(3, 4, 5)]

    assert total_area(shapes) == 12


def test_largest_and_sort():
    small = Circle(1)
    big = Rectangle(10, 10)

    assert largest([small, big]) is big
    assert sort_by_area([big, small]) == [small, big]


def test_circle_perimeter():
    assert Circle(1).perimeter() == 2 * math.pi


def test_incorrect_triangle_fails():
    with pytest.raises(ValueError):
        Triangle(1, 2, 3)


if __name__ == "__main__":
    demo()
