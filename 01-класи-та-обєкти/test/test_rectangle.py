"""Тести для Rectangle (задача 1.2)."""

from rectangle import Rectangle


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
