"""Тести для Employee (задача 2.1)."""

from employee import Employee


def setup_function() -> None:
    Employee.count = 0


def test_default_salary() -> None:
    e = Employee("Ann")
    assert e.salary == 10000
    assert e.name == "Ann"


def test_custom_salary() -> None:
    e = Employee("Bob", 20000)
    assert e.salary == 20000


def test_raise_salary() -> None:
    e = Employee("Cat", 10000)
    e.raise_salary(10)
    assert e.salary == 11000


def test_count() -> None:
    assert Employee.count == 0
    Employee("A")
    Employee("B")
    assert Employee.count == 2


def test_negative_salary_raises() -> None:
    try:
        Employee("X", -1)
        assert False
    except ValueError:
        pass


def test_negative_percent_raises() -> None:
    e = Employee("Y")
    try:
        e.raise_salary(-5)
        assert False
    except ValueError:
        pass


def test_independence() -> None:
    a = Employee("A", 10000)
    b = Employee("B", 10000)
    a.raise_salary(50)
    assert a.salary == 15000
    assert b.salary == 10000
