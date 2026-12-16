"""Тема 03 — Rectangle."""

import pytest


class Rectangle:
    """Rectangle with positive sides."""

    def __init__(self, width: float, height: float):
        """Create a rectangle."""
        self.width = width
        self.height = height

    @property
    def width(self) -> float:
        """Width of the rectangle."""
        return self._width

    @width.setter
    def width(self, value: float):
        """Set a positive width."""
        self._check_side(value)
        self._width = value

    @property
    def height(self) -> float:
        """Height of the rectangle."""
        return self._height

    @height.setter
    def height(self, value: float):
        """Set a positive height."""
        self._check_side(value)
        self._height = value

    @property
    def area(self) -> float:
        """Area of the rectangle."""
        return self.width * self.height

    @property
    def perimeter(self) -> float:
        """Perimeter of the rectangle."""
        return 2 * (self.width + self.height)

    @staticmethod
    def _check_side(value: float):
        """Reject sides that are not positive."""
        if value <= 0:
            raise ValueError("Side must be positive.")


def demo() -> None:
    # area and perimeter
    rectangle = Rectangle(2, 5)
    print('rectangle.area', "->", rectangle.area)
    print('rectangle.perimeter', "->", rectangle.perimeter)

    # area changes with width
    rectangle = Rectangle(2, 5)
    rectangle.width = 4
    print('rectangle.area', "->", rectangle.area)


# --- тести ---

def test_area_and_perimeter():
    rectangle = Rectangle(2, 5)

    assert rectangle.area == 10
    assert rectangle.perimeter == 14


def test_area_changes_with_width():
    rectangle = Rectangle(2, 5)

    rectangle.width = 4

    assert rectangle.area == 20


@pytest.mark.parametrize("width, height", [(0, 1), (1, -1)])
def test_incorrect_sides_fail(width, height):
    with pytest.raises(ValueError):
        Rectangle(width, height)


if __name__ == "__main__":
    demo()
