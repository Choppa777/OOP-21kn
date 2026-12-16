"""Задача 2.1 — клас Employee."""


class Employee:
    """Працівник з ім'ям і зарплатою. Рахує кількість створених об'єктів."""

    count: int = 0

    def __init__(self, name: str, salary: float = 10000) -> None:
        """Створює працівника. salary за замовчуванням 10000."""
        if salary < 0:
            raise ValueError("salary must be non-negative")
        self.name = name
        self.salary = float(salary)
        Employee.count += 1

    def raise_salary(self, percent: float) -> None:
        """Підвищує зарплату на заданий відсоток."""
        if percent < 0:
            raise ValueError("percent must be non-negative")
        self.salary *= 1 + percent / 100

    def __repr__(self) -> str:
        return f"Employee({self.name!r}, salary={self.salary})"


def demo() -> None:
    Employee.count = 0
    e1 = Employee("Олена")
    e2 = Employee("Ігор", 15000)
    e3 = Employee("Марія", 12000)
    e1.raise_salary(10)
    print(e1)
    print(e2)
    print("count:", Employee.count)


if __name__ == "__main__":
    demo()
