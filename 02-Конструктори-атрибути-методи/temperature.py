"""Задача 2.2 — клас Temperature."""


class Temperature:
    """Температура в градусах Цельсія з конвертерами."""

    def __init__(self, celsius: float) -> None:
        """Створює температуру в Цельсіях."""
        if not Temperature.is_valid(celsius):
            raise ValueError("temperature below absolute zero")
        self.celsius = float(celsius)

    @classmethod
    def from_fahrenheit(cls, f: float) -> "Temperature":
        """Створює з градусів Фаренгейта."""
        return cls((f - 32) * 5 / 9)

    @classmethod
    def from_kelvin(cls, k: float) -> "Temperature":
        """Створює з Кельвінів."""
        return cls(k - 273.15)

    def to_fahrenheit(self) -> float:
        """Повертає температуру у Фаренгейтах."""
        return self.celsius * 9 / 5 + 32

    @staticmethod
    def is_valid(c: float) -> bool:
        """Чи валідна температура в Цельсіях (>= -273.15)."""
        return c >= -273.15

    def __repr__(self) -> str:
        return f"Temperature({self.celsius}°C)"


def demo() -> None:
    t1 = Temperature(25)
    t2 = Temperature.from_fahrenheit(77)
    t3 = Temperature.from_kelvin(300)
    print(t1, "-> F:", round(t1.to_fahrenheit(), 1))
    print(t2, "-> F:", round(t2.to_fahrenheit(), 1))
    print(t3)


if __name__ == "__main__":
    demo()
