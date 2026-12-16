"""Тести до задачі 12.9."""

import pytest

from task_12_9 import CachedRates, FixedRates, Money


RATES = {("USD", "UAH"): 40.0}


def test_convert():
    result = Money(10, "USD").convert("UAH", FixedRates(RATES))

    assert result == Money(400, "UAH")


def test_cache_asks_source_once():
    provider = CachedRates(FixedRates(RATES))

    Money(1, "USD").convert("UAH", provider)
    Money(2, "USD").convert("UAH", provider)

    assert provider.source_calls == 1


def test_unknown_rate_fails():
    with pytest.raises(ValueError):
        Money(1, "EUR").convert("UAH", FixedRates(RATES))
