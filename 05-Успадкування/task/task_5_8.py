"""Задача 5.8 — EqMixin, ReprMixin, Book, Point."""


class EqMixin:
    """Compares objects by their attributes."""

    def __eq__(self, other) -> bool:
        if type(self) is not type(other):
            return NotImplemented

        return vars(self) == vars(other)


class ReprMixin:
    """Builds __repr__ from the attributes of an object."""

    def __repr__(self) -> str:
        attributes = ", ".join(
            f"{name}={value!r}" for name, value in vars(self).items())

        return f"{type(self).__name__}({attributes})"


class Book(ReprMixin, EqMixin):
    """Book with a title and an author."""

    def __init__(self, title: str, author: str):
        self.title = title
        self.author = author


class Point(ReprMixin, EqMixin):
    """Point on a plane."""

    def __init__(self, x: float, y: float):
        self.x = x
        self.y = y


def demo() -> None:
    # repr
    print('repr(Point(1, 2))', "->", repr(Point(1, 2)))

    # equal by attributes
    print("Book('A', 'B')", "->", Book('A', 'B'))
    print('Point(1, 2)', "->", Point(1, 2))

    # different types are not equal
    print('Point(1, 2)', "->", Point(1, 2))
    print('isinstance(Point(0, 0), EqMixin)', "->", isinstance(Point(0, 0), EqMixin))


# --- тести ---

def test_repr():
    assert repr(Point(1, 2)) == "Point(x=1, y=2)"


def test_equal_by_attributes():
    assert Book("A", "B") == Book("A", "B")
    assert Point(1, 2) != Point(2, 1)


def test_different_types_are_not_equal():
    assert Point(1, 2) != Book(1, 2)
    assert isinstance(Point(0, 0), EqMixin)


if __name__ == "__main__":
    demo()
