"""Тести до задачі 6.3."""

from task_6_3 import chorus, Duck, Person, Robot


def test_collects_quotes():
    assert chorus([Duck(), Robot()]) == ["Quack!", "Beep-boop."]


def test_skips_objects_without_quote():
    assert chorus([1, Person(), "text"]) == ["Hello!"]


def test_empty_list():
    assert chorus([]) == []
