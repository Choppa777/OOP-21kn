"""Задача 10.9 — Employee, sort_employees, group_by, top_n, dept_totals."""

from dataclasses import dataclass


@dataclass
class Employee:
    """Employee of a department."""

    name: str
    dept: str
    salary: float


def sort_employees(items: list[Employee]) -> list[Employee]:
    """Sort by department, then by salary from the biggest."""
    return sorted(items, key=lambda item: (item.dept, -item.salary))


def group_by(items: list, key) -> dict:
    """Group items by the result of key()."""
    groups = {}

    for item in items:
        groups.setdefault(key(item), []).append(item)

    return groups


def top_n(items: list[Employee], n: int) -> list[Employee]:
    """Return n employees with the biggest salaries."""
    ranked = sorted(items, key=lambda item: item.salary, reverse=True)

    return ranked[:max(n, 0)]


def dept_totals(items: list[Employee]) -> dict[str, float]:
    """Return sum of salaries of every department."""
    groups = group_by(items, lambda item: item.dept)

    return {dept: sum(item.salary for item in employees)
            for dept, employees in groups.items()}


def demo() -> None:
    # sort employees
    print('sort_employees(ALL)', "->", sort_employees(ALL))

    # group by
    groups = group_by(ALL, lambda item: item.dept)
    print('groups', "->", groups)

    # top n
    print('top_n(ALL, 2)', "->", top_n(ALL, 2))


# --- тести ---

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


if __name__ == "__main__":
    demo()
