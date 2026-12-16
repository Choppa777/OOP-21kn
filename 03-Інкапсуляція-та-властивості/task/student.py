"""Тема 03 — Student."""

import pytest


class Student:
    """Student with a constant id and a list of grades."""

    MAX_GRADE = 100

    def __init__(self, student_id: int, name: str):
        """Create a student."""
        self._id = student_id
        self.name = name
        self._grades: list[int] = []

    @property
    def id(self) -> int:
        """Id of the student."""
        return self._id

    @property
    def name(self) -> str:
        """Name of the student."""
        return self._name

    @name.setter
    def name(self, value: str):
        """Set a name that is not empty."""
        if not value.strip():
            raise ValueError("Name can't be empty.")

        self._name = value.strip()

    @property
    def grades(self) -> tuple[int, ...]:
        """Grades that can't be changed from outside."""
        return tuple(self._grades)

    def add_grade(self, grade: int):
        """Add a grade from 0 to 100."""
        if grade < 0 or grade > self.MAX_GRADE:
            raise ValueError("Grade must be between 0 and 100.")

        self._grades.append(grade)


def demo() -> None:
    # add grade
    student = Student(1, 'Ivan')
    student.add_grade(90)
    print('student.grades', "->", student.grades)


# --- тести ---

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


if __name__ == "__main__":
    demo()
