"""Задача 1.2 — клас Rectangle."""


class Rectangle:
    """Прямокутник із шириною та висотою."""

    def __init__(self, width: float, height: float) -> None:
        if width < 0 or height < 0:
            raise ValueError("width and height must be non-negative")
        self.width = float(width)
        self.height = float(height)

    def area(self) -> float:
        """Площа прямокутника."""
        return self.width * self.height

    def perimeter(self) -> float:
        """Периметр прямокутника."""
        return 2 * (self.width + self.height)

    def is_square(self) -> bool:
        """Чи є фігура квадратом."""
        return self.width == self.height

    def __repr__(self) -> str:
        return f"Rectangle({self.width}, {self.height})"


def demo() -> None:
    r1 = Rectangle(4, 5)
    r2 = Rectangle(3, 3)
    r3 = Rectangle(2, 6)
    print(r1, "area=", r1.area(), "perim=", r1.perimeter(), "square?", r1.is_square())
    print(r2, "square?", r2.is_square())
    print(r3, "area=", r3.area())


# --- тести ---

def test_area_perimeter() -> None:
    r = Rectangle(4, 5)
    assert r.area() == 20
    assert r.perimeter() == 18


def test_is_square() -> None:
    assert Rectangle(3, 3).is_square()
    assert not Rectangle(2, 3).is_square()


def test_zero_width() -> None:
    r = Rectangle(0, 5)
    assert r.area() == 0
    assert r.perimeter() == 10


def test_zero_both() -> None:
    r = Rectangle(0, 0)
    assert r.area() == 0
    assert r.perimeter() == 0
    assert r.is_square()


def test_negative_raises() -> None:
    try:
        Rectangle(-1, 5)
        assert False, "should raise"
    except ValueError:
        pass
    try:
        Rectangle(3, -2)
        assert False, "should raise"
    except ValueError:
        pass


def test_float_values() -> None:
    r = Rectangle(2.5, 4.0)
    assert r.area() == 10.0
    assert r.perimeter() == 13.0


def test_independence() -> None:
    a = Rectangle(2, 3)
    b = Rectangle(2, 3)
    a.width = 10
    assert b.width == 2


if __name__ == "__main__":
    demo()
