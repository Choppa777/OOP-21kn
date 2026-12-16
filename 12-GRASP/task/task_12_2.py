"""Задача 12.2 — Enrollment, Course."""

from dataclasses import dataclass

import pytest


@dataclass(frozen=True)
class Enrollment:
    """Information Expert: stores data of one enrollment."""

    student: str
    course: str


class Course:
    """Creator: contains enrollments, so it creates them."""

    def __init__(self, title: str, capacity: int):
        """Create a course."""
        if capacity <= 0:
            raise ValueError("Capacity must be positive.")

        self.title = title
        self._capacity = capacity
        self._enrollments: list[Enrollment] = []

    def enroll(self, student: str) -> Enrollment:
        """Add a student to the course."""
        if student in self.students():
            raise ValueError("Student is already enrolled.")

        if len(self._enrollments) >= self._capacity:
            raise ValueError("Course is full.")

        enrollment = Enrollment(student, self.title)
        self._enrollments.append(enrollment)

        return enrollment

    def students(self) -> tuple[str, ...]:
        """Return enrolled students."""
        return tuple(item.student for item in self._enrollments)


def demo() -> None:
    # enroll
    course = Course('OOP', 2)
    enrollment = course.enroll('Ivan')
    print('enrollment.course', "->", enrollment.course)
    print('course.students()', "->", course.students())


# --- тести ---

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


if __name__ == "__main__":
    demo()
