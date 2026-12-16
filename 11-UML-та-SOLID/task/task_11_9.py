"""Задача 11.9 — SalaryStrategy, DeveloperSalary, ManagerSalary, Employee, PayslipFormatter…"""

from abc import ABC, abstractmethod
from dataclasses import dataclass


class SalaryStrategy(ABC):
    """Way to calculate a salary."""

    @abstractmethod
    def calculate(self, base: float) -> float:
        pass


class DeveloperSalary(SalaryStrategy):
    """Developer gets the base salary."""

    def calculate(self, base: float) -> float:
        return base


class ManagerSalary(SalaryStrategy):
    """Manager gets a 20 % bonus."""

    BONUS = 0.2

    def calculate(self, base: float) -> float:
        return base * (1 + self.BONUS)


@dataclass(frozen=True)
class Employee:
    """Data of an employee."""

    name: str
    base_salary: float
    strategy: SalaryStrategy

    def salary(self) -> float:
        return self.strategy.calculate(self.base_salary)


class PayslipFormatter:
    """Creates text of a payslip."""

    def format(self, employee: Employee) -> str:
        return f"{employee.name}: {employee.salary():.2f} UAH"


class EmployeeRepository(ABC):
    """Storage of employees."""

    @abstractmethod
    def save(self, employee: Employee):
        pass


class InMemoryEmployeeRepository(EmployeeRepository):
    """Keeps employees in memory."""

    def __init__(self):
        self.employees: list[Employee] = []

    def save(self, employee: Employee):
        self.employees.append(employee)


class Payroll:
    """Saves an employee and creates a payslip."""

    def __init__(self, repository: EmployeeRepository,
                 formatter: PayslipFormatter):
        self._repository = repository
        self._formatter = formatter

    def process(self, employee: Employee) -> str:
        self._repository.save(employee)

        return self._formatter.format(employee)


def demo() -> None:
    # salaries
    print("Employee('A', 1000, DeveloperSalary()).salary()", "->", Employee('A', 1000, DeveloperSalary()).salary())
    print("Employee('B', 1000, ManagerSalary()).salary()", "->", Employee('B', 1000, ManagerSalary()).salary())

    # process saves and formats
    repository = InMemoryEmployeeRepository()
    employee = Employee('Ivan', 1000, DeveloperSalary())
    payslip = Payroll(repository, PayslipFormatter()).process(employee)
    print('payslip', "->", payslip)
    print('repository.employees', "->", repository.employees)


# --- тести ---

def test_salaries():
    assert Employee("A", 1000, DeveloperSalary()).salary() == 1000
    assert Employee("B", 1000, ManagerSalary()).salary() == 1200


def test_process_saves_and_formats():
    repository = InMemoryEmployeeRepository()
    employee = Employee("Ivan", 1000, DeveloperSalary())

    payslip = Payroll(repository, PayslipFormatter()).process(employee)

    assert payslip == "Ivan: 1000.00 UAH"
    assert repository.employees == [employee]


def test_new_position_needs_no_changes():
    class InternSalary(SalaryStrategy):
        def calculate(self, base: float) -> float:
            return base / 2

    assert Employee("C", 1000, InternSalary()).salary() == 500


if __name__ == "__main__":
    demo()
