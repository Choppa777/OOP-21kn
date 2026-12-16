"""Задача 5.4 — Shape, Rectangle, Square."""

import pytest


class Shape:
    """Base shape."""

    def area(self) -> float:
        raise NotImplementedError


class Rectangle(Shape):
    """Shape with a width and a height."""

    def __init__(self, width: float, height: float):
        if width <= 0 or height <= 0:
            raise ValueError("Sides must be positive.")

        self.width = width
        self.height = height

    def area(self) -> float:
        return self.width * self.height


class Square(Rectangle):
    """Rectangle with equal sides."""

    def __init__(self, side: float):
        super().__init__(side, side)


def demo() -> None:
    # rectangle area
    print('Rectangle(2, 3).area()', "->", Rectangle(2, 3).area())

    # square area
    print('Square(3).area()', "->", Square(3).area())

    # square is rectangle and shape
    square = Square(1)
    print('isinstance(square, Rectangle)', "->", isinstance(square, Rectangle))
    print('isinstance(square, Shape)', "->", isinstance(square, Shape))


# --- тести ---

def test_rectangle_area():
    assert Rectangle(2, 3).area() == 6


def test_square_area():
    assert Square(3).area() == 9


def test_square_is_rectangle_and_shape():
    square = Square(1)

    assert isinstance(square, Rectangle)
    assert isinstance(square, Shape)


def test_incorrect_side_fails():
    with pytest.raises(ValueError):
        Square(0)


if __name__ == "__main__":
    demo()
