"""Тести до задачі 7.5."""

import pytest

from task_7_5 import Circle, Drawable, Label, render_all


def test_cannot_create_protocol():
    with pytest.raises(TypeError):
        Drawable()


def test_classes_match_protocol_without_inheritance():
    assert isinstance(Circle(1), Drawable)
    assert Drawable not in Circle.__mro__


def test_render_all_skips_other_objects():
    result = render_all([Label("a"), 1, "text"])

    assert result == ["Label: a"]
