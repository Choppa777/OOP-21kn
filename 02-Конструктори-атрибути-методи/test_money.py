"""Тести для Money (задача 2.7)."""

from money import Money


def test_from_kopiyky() -> None:
    m = Money(1250)
    assert m.kopiyky == 1250
    assert m.to_float() == 12.5


def test_from_float() -> None:
    m = Money.from_float(99.99)
    assert m.kopiyky == 9999


def test_from_string() -> None:
    m = Money.from_string("12.50")
    assert m.kopiyky == 1250


def test_str() -> None:
    m = Money(1250)
    assert str(m) == "12.50 грн"


def test_zero() -> None:
    m = Money(0)
    assert m.to_float() == 0.0
    assert str(m) == "0.00 грн"


def test_negative() -> None:
    m = Money(-500)
    assert m.to_float() == -5.0


def test_roundtrip() -> None:
    m = Money.from_float(7.89)
    assert abs(m.to_float() - 7.89) < 1e-9
