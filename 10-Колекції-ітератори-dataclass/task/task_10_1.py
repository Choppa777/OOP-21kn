"""Задача 10.1 — Point, Student."""

from dataclasses import dataclass, field, asdict, replace


@dataclass(order=True)
class Point:
    """Point that can be compared and sorted."""

    x: float
    y: float


@dataclass
class Student:
    """Student with a group and grades."""

    name: str
    group: str = "КН-21"
    grades: list[int] = field(default_factory=list)


def demo() -> None:
    # eq and repr
    print('Point(1, 2)', "->", Point(1, 2))
    print('repr(Point(1, 2))', "->", repr(Point(1, 2)))

    # points are sorted
    points = [Point(2, 0), Point(1, 5), Point(1, 1)]
    print('sorted(points)', "->", sorted(points))

    # asdict and replace
    student = Student('Ivan')
    other = replace(student, group='КН-22')
    print('asdict(student)', "->", asdict(student))
    print('other.group', "->", other.group)


# --- тести ---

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


if __name__ == "__main__":
    demo()
