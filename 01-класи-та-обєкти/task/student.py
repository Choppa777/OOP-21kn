"""Задача 1.5 — клас Student."""


class Student:
    """Студент із прізвищем і списком оцінок."""

    def __init__(self, last_name: str) -> None:
        self.last_name = last_name
        self.grades: list[float] = []

    def add_grade(self, g: float) -> None:
        """Додає оцінку (0..100)."""
        if not 0 <= g <= 100:
            raise ValueError("grade must be in [0, 100]")
        self.grades.append(float(g))

    def average(self) -> float:
        """Середній бал (0, якщо оцінок немає)."""
        if not self.grades:
            return 0.0
        return sum(self.grades) / len(self.grades)

    def best(self) -> float | None:
        """Найкраща оцінка або None."""
        return max(self.grades) if self.grades else None

    def has_debt(self) -> bool:
        """Чи є оцінка нижче 60."""
        return any(g < 60 for g in self.grades)

    def __repr__(self) -> str:
        return f"Student({self.last_name!r}, grades={self.grades})"


def demo() -> None:
    s1 = Student("Іваненко")
    s2 = Student("Петренко")
    s1.add_grade(85)
    s1.add_grade(90)
    s1.add_grade(55)
    s2.add_grade(70)
    print(s1.last_name, "avg=", round(s1.average(), 1), "best=", s1.best(), "debt?", s1.has_debt())
    print(s2.last_name, "avg=", s2.average(), "debt?", s2.has_debt())


# --- тести ---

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


if __name__ == "__main__":
    demo()
