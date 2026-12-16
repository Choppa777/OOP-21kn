"""Тема 02 — Employee."""

import pytest


class Employee:
    """Employee with a salary. Counts all created employees."""

    count = 0

    def __init__(self, name: str, salary: float = 10000):
        """Create an employee."""
        if salary < 0:
            raise ValueError("Salary can't be negative.")

        self.name = name
        self.salary = salary
        Employee.count += 1

    def raise_salary(self, percent: float):
        """Raise the salary by the given percentage."""
        if percent < 0:
            raise ValueError("Percent can't be negative.")

        self.salary += self.salary * percent / 100


def demo() -> None:
    # default salary
    print("Employee('Ivan').salary", "->", Employee('Ivan').salary)

    # count increases
    before = Employee.count
    Employee('Ivan')
    Employee('Olena')
    print('Employee.count', "->", Employee.count)

    # raise salary
    employee = Employee('Ivan', 1000)
    employee.raise_salary(10)
    print('employee.salary', "->", employee.salary)


# --- тести ---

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


if __name__ == "__main__":
    demo()
