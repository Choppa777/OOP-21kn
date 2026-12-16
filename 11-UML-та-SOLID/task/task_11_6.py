"""Задача 11.6 — Shape, Rectangle, Square, stretch."""

from abc import ABC, abstractmethod
from dataclasses import dataclass, replace


class Shape(ABC):
    """Immutable shape."""

    @abstractmethod
    def area(self) -> float:
        pass


@dataclass(frozen=True)
class Rectangle(Shape):
    """Rectangle that returns new objects on changes."""

    width: float
    height: float

    def with_width(self, width: float) -> "Rectangle":
        return replace(self, width=width)

    def with_height(self, height: float) -> "Rectangle":
        return replace(self, height=height)

    def area(self) -> float:
        return self.width * self.height


@dataclass(frozen=True)
class Square(Shape):
    """Square is a shape, but not a rectangle subclass."""

    side: float

    def area(self) -> float:
        return self.side ** 2


WIDTH = 5
HEIGHT = 4


def stretch(rect: Rectangle) -> Rectangle:
    return rect.with_width(WIDTH).with_height(HEIGHT)


def demo() -> None:
    # stretch area
    print('stretch(Rectangle(1, 1)).area()', "->", stretch(Rectangle(1, 1)).area())

    # original is not changed
    rect = Rectangle(1, 2)
    stretch(rect)
    print('rect', "->", rect)

    # square is not rectangle
    print('Square(3).area()', "->", Square(3).area())
    print('isinstance(Square(3), Rectangle)', "->", isinstance(Square(3), Rectangle))


# --- тести ---

def test_stretch_area():
    assert stretch(Rectangle(1, 1)).area() == 20


def test_original_is_not_changed():
    rect = Rectangle(1, 2)

    stretch(rect)

    assert rect == Rectangle(1, 2)


def test_square_is_not_rectangle():
    assert Square(3).area() == 9
    assert not isinstance(Square(3), Rectangle)


if __name__ == "__main__":
    demo()
