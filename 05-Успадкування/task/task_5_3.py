"""Задача 5.3 — Employee, Developer, Manager, total_payroll."""


class Employee:
    """Employee with a base rate."""

    def __init__(self, name: str, rate: float):
        if rate < 0:
            raise ValueError("Rate can't be negative.")

        self.name = name
        self.rate = rate

    def pay(self) -> float:
        return self.rate


class Developer(Employee):
    """Employee with an extra payment for every level."""

    LEVEL_BONUS = 1000

    def __init__(self, name: str, rate: float, level: int):
        super().__init__(name, rate)
        self.level = level

    def pay(self) -> float:
        return super().pay() + self.level * self.LEVEL_BONUS


class Manager(Employee):
    """Employee that gets a bonus."""

    def __init__(self, name: str, rate: float, bonus: float):
        super().__init__(name, rate)
        self.bonus = bonus

    def pay(self) -> float:
        return super().pay() + self.bonus


def total_payroll(employees: list[Employee]) -> float:
    return sum(employee.pay() for employee in employees)


def demo() -> None:
    # manager pay has bonus
    print("Manager('A', 1000, 500).pay()", "->", Manager('A', 1000, 500).pay())

    # developer pay depends on level
    print("Developer('B', 1000, 2).pay()", "->", Developer('B', 1000, 2).pay())

    # total payroll
    employees = [Employee('A', 100), Manager('B', 100, 50)]
    print('total_payroll(employees)', "->", total_payroll(employees))


# --- тести ---

def test_manager_pay_has_bonus():
    assert Manager("A", 1000, 500).pay() == 1500


def test_developer_pay_depends_on_level():
    assert Developer("B", 1000, 2).pay() == 3000


def test_total_payroll():
    employees = [Employee("A", 100), Manager("B", 100, 50)]

    assert total_payroll(employees) == 250


def test_manager_is_employee():
    assert isinstance(Manager("A", 1, 1), Employee)


if __name__ == "__main__":
    demo()
