"""Задача 2.3 — клас Date."""


class Date:
    """Дата (рік, місяць, день)."""

    def __init__(self, year: int, month: int, day: int) -> None:
        """Створює дату. Перевіряє місяць і день."""
        if not 1 <= month <= 12:
            raise ValueError("month must be 1..12")
        max_day = Date._days_in(year, month)
        if not 1 <= day <= max_day:
            raise ValueError(f"day must be 1..{max_day}")
        self.year = year
        self.month = month
        self.day = day

    @classmethod
    def from_string(cls, s: str) -> "Date":
        """Створює дату з рядка 'РРРР-ММ-ДД'."""
        parts = s.split("-")
        if len(parts) != 3:
            raise ValueError("expected YYYY-MM-DD")
        year, month, day = int(parts[0]), int(parts[1]), int(parts[2])
        return cls(year, month, day)

    @staticmethod
    def is_leap(year: int) -> bool:
        """Чи є рік високосним."""
        return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)

    @staticmethod
    def _days_in(year: int, month: int) -> int:
        days = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
        if month == 2 and Date.is_leap(year):
            return 29
        return days[month - 1]

    def days_in_month(self) -> int:
        """Кількість днів у місяці цієї дати."""
        return Date._days_in(self.year, self.month)

    def __repr__(self) -> str:
        return f"Date({self.year}-{self.month:02d}-{self.day:02d})"


def demo() -> None:
    d1 = Date(2024, 2, 29)
    d2 = Date.from_string("2023-12-31")
    d3 = Date(2020, 1, 1)
    print(d1, "days:", d1.days_in_month(), "leap?", Date.is_leap(2024))
    print(d2, "days:", d2.days_in_month())
    print(d3)


if __name__ == "__main__":
    demo()
