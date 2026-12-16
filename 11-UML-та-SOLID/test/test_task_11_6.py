"""Тести до задачі 11.6."""

from task_11_6 import Rectangle, Square, stretch


def test_stretch_area():
    assert stretch(Rectangle(1, 1)).area() == 20


def test_original_is_not_changed():
    rect = Rectangle(1, 2)

    stretch(rect)

    assert rect == Rectangle(1, 2)


def test_square_is_not_rectangle():
    assert Square(3).area() == 9
    assert not isinstance(Square(3), Rectangle)
