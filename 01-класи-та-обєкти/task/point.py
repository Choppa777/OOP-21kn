"""Задача 1.1 — клас Point (точка на площині)."""

from __future__ import annotations

import math


class Point:
    """Точка на площині з координатами (x, y)."""

    def __init__(self, x: float = 0.0, y: float = 0.0) -> None:
        self.x = float(x)
        self.y = float(y)

    def distance_to(self, other: Point) -> float:
        """Повертає евклідову відстань до іншої точки."""
        return math.hypot(self.x - other.x, self.y - other.y)

    def move(self, dx: float, dy: float) -> None:
        """Зсуває точку на (dx, dy)."""
        self.x += dx
        self.y += dy

    def is_origin(self) -> bool:
        """Чи є точка початком координат."""
        return self.x == 0.0 and self.y == 0.0

    def __repr__(self) -> str:
        return f"Point({self.x}, {self.y})"


def demo() -> None:
    p1 = Point(0, 0)
    p2 = Point(3, 4)
    p3 = Point(1, 1)

    print("p1:", p1, "origin?", p1.is_origin())
    print("p2:", p2, "distance to p1:", p2.distance_to(p1))
    p3.move(2, 3)
    print("p3 after move:", p3)


# --- тести ---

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


if __name__ == "__main__":
    demo()
