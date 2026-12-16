"""Задача 7.5 — Circle, Drawable, Label, render_all."""

from typing import Protocol, runtime_checkable

import pytest


class Circle:
    """Circle that can be drawn."""

    def __init__(self, radius: float):
        self.radius = radius

    def draw(self) -> str:
        return f"Circle with radius {self.radius}"


@runtime_checkable
class Drawable(Protocol):
    """Anything that has draw()."""

    def draw(self) -> str:
        ...


class Label:
    """Text label that can be drawn."""

    def __init__(self, text: str):
        self.text = text

    def draw(self) -> str:
        return f"Label: {self.text}"


def render_all(items: list) -> list[str]:
    return [item.draw() for item in items if isinstance(item, Drawable)]


def demo() -> None:
    # classes match protocol without inheritance
    print('isinstance(Circle(1), Drawable)', "->", isinstance(Circle(1), Drawable))
    print('Drawable', "->", Drawable)

    # render all skips other objects
    result = render_all([Label('a'), 1, 'text'])
    print('result', "->", result)


# --- тести ---

def test_cannot_create_protocol():
    with pytest.raises(TypeError):
        Drawable()


def test_classes_match_protocol_without_inheritance():
    assert isinstance(Circle(1), Drawable)
    assert Drawable not in Circle.__mro__


def test_render_all_skips_other_objects():
    result = render_all([Label("a"), 1, "text"])

    assert result == ["Label: a"]


if __name__ == "__main__":
    demo()
