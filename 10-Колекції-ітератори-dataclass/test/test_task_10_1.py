"""Тести до задачі 10.1."""

from dataclasses import asdict, replace

from task_10_1 import Point, Student


def test_eq_and_repr():
    assert Point(1, 2) == Point(1, 2)
    assert repr(Point(1, 2)) == "Point(x=1, y=2)"


def test_points_are_sorted():
    points = [Point(2, 0), Point(1, 5), Point(1, 1)]

    assert sorted(points) == [Point(1, 1), Point(1, 5), Point(2, 0)]


def test_asdict_and_replace():
    student = Student("Ivan")
    other = replace(student, group="КН-22")

    assert asdict(student) == {
        "name": "Ivan", "group": "КН-21", "grades": []}
    assert other.group == "КН-22"


def test_students_do_not_share_grades():
    first = Student("Ivan")
    first.grades.append(90)

    assert Student("Olena").grades == []
