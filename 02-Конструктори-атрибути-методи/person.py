"""Задача 2.8 — клас Person."""


class Person:
    """Людина з ім'ям і прізвищем."""

    def __init__(self, first_name: str, last_name: str) -> None:
        """Створює особу."""
        self.first_name = first_name
        self.last_name = last_name

    @classmethod
    def from_full_name(cls, full: str) -> "Person":
        """Створює з рядка 'Ім'я Прізвище'."""
        parts = full.strip().split()
        if len(parts) < 2:
            raise ValueError("expected 'First Last'")
        return cls(parts[0], parts[-1])

    def full_name(self) -> str:
        """Повне ім'я."""
        return f"{self.first_name} {self.last_name}"

    def initials(self) -> str:
        """Ініціали, напр. 'І.К.'."""
        return f"{self.first_name[0]}.{self.last_name[0]}."

    def __repr__(self) -> str:
        return f"Person({self.first_name!r}, {self.last_name!r})"


def demo() -> None:
    p1 = Person("Іван", "Коваль")
    p2 = Person.from_full_name("Олена Шевченко")
    p3 = Person.from_full_name("Марія Іванівна Петренко")
    print(p1.full_name(), p1.initials())
    print(p2.full_name(), p2.initials())
    print(p3.full_name(), p3.initials())


if __name__ == "__main__":
    demo()
