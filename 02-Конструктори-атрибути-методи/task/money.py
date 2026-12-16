"""Тема 02 — Money."""

import pytest


class Money:
    """Amount of money stored in kopiykas."""

    KOPIYKAS_IN_HRYVNIA = 100

    def __init__(self, kopiykas: int):
        """Create money from a number of kopiykas."""
        if kopiykas < 0:
            raise ValueError("Amount can't be negative.")

        self.kopiykas = kopiykas

    @classmethod
    def from_float(cls, amount: float) -> "Money":
        """Create money from hryvnias."""
        return cls(round(amount * cls.KOPIYKAS_IN_HRYVNIA))

    @classmethod
    def from_string(cls, text: str) -> "Money":
        """Create money from a string like '12.50'."""
        return cls.from_float(float(text))

    def to_float(self) -> float:
        """Return amount in hryvnias."""
        return self.kopiykas / self.KOPIYKAS_IN_HRYVNIA

    def __str__(self) -> str:
        """Return amount in format '12.50 грн'."""
        return f"{self.to_float():.2f} грн"


def demo() -> None:
    # from float
    print('Money.from_float(12.5).kopiykas', "->", Money.from_float(12.5).kopiykas)

    # from string
    print("Money.from_string('12.50').to_float()", "->", Money.from_string('12.50').to_float())

    # str format
    print('str(Money(1250))', "->", str(Money(1250)))


# --- тести ---

def test_from_float():
    assert Money.from_float(12.5).kopiykas == 1250


def test_from_string():
    assert Money.from_string("12.50").to_float() == 12.5


def test_str_format():
    assert str(Money(1250)) == "12.50 грн"


@pytest.mark.parametrize("text", ["abc", "-1"])
def test_incorrect_string_fails(text):
    with pytest.raises(ValueError):
        Money.from_string(text)


if __name__ == "__main__":
    demo()
