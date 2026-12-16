"""Тести для Employee (тема 02)."""

import pytest

from employee import Employee


def test_default_salary():
    assert Employee("Ivan").salary == 10000


def test_count_increases():
    before = Employee.count

    Employee("Ivan")
    Employee("Olena")

    assert Employee.count == before + 2


def test_raise_salary():
    employee = Employee("Ivan", 1000)

    employee.raise_salary(10)

    assert employee.salary == 1100


def test_negative_raise_fails():
    with pytest.raises(ValueError):
        Employee("Ivan").raise_salary(-5)
