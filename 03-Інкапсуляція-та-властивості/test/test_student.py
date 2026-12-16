"""Тести для Student (тема 03)."""

import pytest

from student import Student


def test_id_is_read_only():
    student = Student(1, "Ivan")

    with pytest.raises(AttributeError):
        student.id = 2


def test_add_grade():
    student = Student(1, "Ivan")

    student.add_grade(90)

    assert student.grades == (90,)


def test_incorrect_grade_fails():
    with pytest.raises(ValueError):
        Student(1, "Ivan").add_grade(-1)
