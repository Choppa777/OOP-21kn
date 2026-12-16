"""Тести для Point (задача 1.1)."""

from point import Point


def test_distance_classic() -> None:
    assert Point(0, 0).distance_to(Point(3, 4)) == 5.0


def test_distance_same_point() -> None:
    p = Point(7, -2)
    assert p.distance_to(p) == 0.0


def test_distance_negative_coords() -> None:
    assert Point(-1, -1).distance_to(Point(2, 3)) == 5.0


def test_move_and_origin() -> None:
    p = Point(1, 1)
    assert not p.is_origin()
    p.move(-1, -1)
    assert p.is_origin()


def test_move_zero() -> None:
    p = Point(5, 5)
    p.move(0, 0)
    assert p.x == 5 and p.y == 5


def test_move_negative() -> None:
    p = Point(10, 10)
    p.move(-3, -7)
    assert p.x == 7 and p.y == 3


def test_default_is_origin() -> None:
    assert Point().is_origin()


def test_independence() -> None:
    a = Point(1, 2)
    b = Point(1, 2)
    a.move(5, 0)
    assert a.x == 6 and b.x == 1


def test_distance_symmetry() -> None:
    a, b = Point(1, 2), Point(4, 6)
    assert a.distance_to(b) == b.distance_to(a)
