"""Тема 03 — Circle."""

import math

import pytest


class Circle:
    """Circle that caches its area."""

    def __init__(self, radius: float):
        """Create a circle."""
        self._compute_count = 0
        self.radius = radius

    @property
    def radius(self) -> float:
        """Radius of the circle."""
        return self._radius

    @radius.setter
    def radius(self, value: float):
        """Set a positive radius and reset the cache."""
        if value <= 0:
            raise ValueError("Radius must be positive.")

        self._radius = value
        self._area = None

    @property
    def area(self) -> float:
        """Area, calculated only when the radius changes."""
        if self._area is None:
            self._area = math.pi * self.radius ** 2
            self._compute_count += 1

        return self._area

    @property
    def compute_count(self) -> int:
        """How many times the area was calculated."""
        return self._compute_count


def demo() -> None:
    # area is calculated once
    circle = Circle(1)
    print('circle.area == circle.area == math.pi', "->", circle.area == circle.area == math.pi)
    print('circle.compute_count', "->", circle.compute_count)

    # new radius resets cache
    circle = Circle(1)
    first_area = circle.area
    circle.radius = 2
    print('circle.area', "->", circle.area)
    print('circle.compute_count', "->", circle.compute_count)


# --- тести ---

def test_area_is_calculated_once():
    circle = Circle(1)

    assert circle.area == circle.area == math.pi
    assert circle.compute_count == 1


def test_new_radius_resets_cache():
    circle = Circle(1)
    first_area = circle.area

    circle.radius = 2

    assert circle.area == first_area * 4
    assert circle.compute_count == 2


def test_incorrect_radius_fails():
    with pytest.raises(ValueError):
        Circle(0)


if __name__ == "__main__":
    demo()
