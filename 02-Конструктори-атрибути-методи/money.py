"""Задача 2.7 — клас Money."""


class Money:
    """Грошова сума в копійках."""

    def __init__(self, kopiyky: int) -> None:
        """Створює суму. kopiyky — ціле число копійок."""
        if not isinstance(kopiyky, int):
            raise TypeError("kopiyky must be int")
        self.kopiyky = kopiyky

    @classmethod
    def from_float(cls, x: float) -> "Money":
        """Створює з гривень (float), округлює до копійки."""
        return cls(round(x * 100))

    @classmethod
    def from_string(cls, s: str) -> "Money":
        """Створює з рядка на кшталт '12.50'."""
        return cls.from_float(float(s))

    def to_float(self) -> float:
        """Повертає суму в гривнях."""
        return self.kopiyky / 100

    def __str__(self) -> str:
        return f"{self.to_float():.2f} грн"

    def __repr__(self) -> str:
        return f"Money({self.kopiyky})"


def demo() -> None:
    m1 = Money(1250)
    m2 = Money.from_float(99.99)
    m3 = Money.from_string("12.50")
    print(m1, "->", m1.to_float())
    print(m2)
    print(m3)


if __name__ == "__main__":
    demo()
