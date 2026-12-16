"""Тести для Student (задача 1.5)."""

from student import Student


def test_average_and_best() -> None:
    s = Student("Test")
    s.add_grade(80)
    s.add_grade(90)
    assert s.average() == 85.0
    assert s.best() == 90


def test_has_debt() -> None:
    s = Student("Test")
    assert not s.has_debt()
    s.add_grade(50)
    assert s.has_debt()


def test_empty() -> None:
    s = Student("Empty")
    assert s.average() == 0.0
    assert s.best() is None
    assert not s.has_debt()


def test_boundary_grades() -> None:
    s = Student("Test")
    s.add_grade(0)
    s.add_grade(100)
    assert s.average() == 50.0
    assert s.best() == 100
    assert s.has_debt()


def test_no_debt_exactly_60() -> None:
    s = Student("Test")
    s.add_grade(60)
    s.add_grade(70)
    assert not s.has_debt()


def test_invalid_grade_low() -> None:
    s = Student("Test")
    try:
        s.add_grade(-1)
        assert False, "should raise"
    except ValueError:
        pass


def test_invalid_grade_high() -> None:
    s = Student("Test")
    try:
        s.add_grade(101)
        assert False, "should raise"
    except ValueError:
        pass


def test_independence() -> None:
    a = Student("A")
    b = Student("B")
    a.add_grade(90)
    assert a.grades == [90]
    assert b.grades == []
