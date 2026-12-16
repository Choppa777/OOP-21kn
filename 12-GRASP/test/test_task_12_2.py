"""Тести до задачі 12.2."""

import pytest

from task_12_2 import Course


def test_enroll():
    course = Course("OOP", 2)

    enrollment = course.enroll("Ivan")

    assert enrollment.course == "OOP"
    assert course.students() == ("Ivan",)


def test_duplicate_fails():
    course = Course("OOP", 2)
    course.enroll("Ivan")

    with pytest.raises(ValueError):
        course.enroll("Ivan")


def test_full_course_fails():
    course = Course("OOP", 1)
    course.enroll("Ivan")

    with pytest.raises(ValueError):
        course.enroll("Olena")
