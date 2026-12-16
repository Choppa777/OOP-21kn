"""Задача 12.9 — RateProvider, CachedRates, FixedRates, Money."""

from abc import ABC, abstractmethod
from dataclasses import dataclass

import pytest


class RateProvider(ABC):
    """Protected Variations: hides where rates come from."""

    @abstractmethod
    def rate(self, source: str, target: str) -> float:
        """Return exchange rate."""


class CachedRates(RateProvider):
    """Protected Variations: adds a cache without changing clients."""

    def __init__(self, source_provider: RateProvider):
        """Wrap another provider."""
        self._provider = source_provider
        self._cache: dict[tuple[str, str], float] = {}
        self.source_calls = 0

    def rate(self, source: str, target: str) -> float:
        """Ask the source only if there is no cached rate."""
        key = (source, target)

        if key not in self._cache:
            self.source_calls += 1
            self._cache[key] = self._provider.rate(source, target)

        return self._cache[key]


class FixedRates(RateProvider):
    """Protected Variations: one of the sources of rates."""

    def __init__(self, rates: dict[tuple[str, str], float]):
        """Create a provider from a table of rates."""
        self._rates = dict(rates)

    def rate(self, source: str, target: str) -> float:
        """Return a rate from the table."""
        if source == target:
            return 1.0

        if (source, target) not in self._rates:
            raise ValueError(f"No rate from {source} to {target}.")

        return self._rates[(source, target)]


@dataclass(frozen=True)
class Money:
    """Information Expert: has the amount, so converts itself."""

    amount: float
    currency: str

    def convert(self, to: str, provider: RateProvider) -> "Money":
        """Return money in another currency."""
        rate = provider.rate(self.currency, to)

        return Money(round(self.amount * rate, 2), to)


def demo() -> None:
    # convert
    result = Money(10, 'USD').convert('UAH', FixedRates(RATES))
    print('result', "->", result)

    # cache asks source once
    provider = CachedRates(FixedRates(RATES))
    Money(1, 'USD').convert('UAH', provider)
    Money(2, 'USD').convert('UAH', provider)
    print('provider.source_calls', "->", provider.source_calls)


# --- тести ---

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


if __name__ == "__main__":
    demo()
