"""Тести для Money (тема 02)."""

import pytest

from money import Money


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
