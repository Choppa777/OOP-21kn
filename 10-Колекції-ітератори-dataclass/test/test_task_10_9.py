"""Тести до задачі 10.9."""

from task_10_9 import Employee, dept_totals, group_by, sort_employees, top_n


IVAN = Employee("Ivan", "IT", 100)
OLENA = Employee("Olena", "IT", 300)
PETRO = Employee("Petro", "HR", 200)
ALL = [IVAN, OLENA, PETRO]


def test_sort_employees():
    assert sort_employees(ALL) == [PETRO, OLENA, IVAN]


def test_group_by():
    groups = group_by(ALL, lambda item: item.dept)

    assert groups == {"IT": [IVAN, OLENA], "HR": [PETRO]}


def test_top_n():
    assert top_n(ALL, 2) == [OLENA, PETRO]


def test_dept_totals():
    assert dept_totals(ALL) == {"IT": 400, "HR": 200}
