"""Тести до задачі 5.8."""

from task_5_8 import Book, EqMixin, Point


def test_repr():
    assert repr(Point(1, 2)) == "Point(x=1, y=2)"


def test_equal_by_attributes():
    assert Book("A", "B") == Book("A", "B")
    assert Point(1, 2) != Point(2, 1)


def test_different_types_are_not_equal():
    assert Point(1, 2) != Book(1, 2)
    assert isinstance(Point(0, 0), EqMixin)
