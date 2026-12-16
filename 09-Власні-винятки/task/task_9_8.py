"""Задача 9.8 — IntervalError, InvariantError, Interval."""

import pytest


class IntervalError(Exception):
    """Base error of intervals."""


class InvariantError(IntervalError):
    """Lower bound became greater than upper bound."""

    def __init__(self, lo: float, hi: float):
        """Remember the incorrect bounds."""
        super().__init__(f"Incorrect interval: {lo} > {hi}.")
        self.lo = lo
        self.hi = hi


class Interval:
    """Interval where lo <= hi is always true."""

    def __init__(self, lo: float, hi: float):
        """Create an interval."""
        self._set_bounds(lo, hi)

    @property
    def lo(self) -> float:
        """Lower bound."""
        return self._lo

    @property
    def hi(self) -> float:
        """Upper bound."""
        return self._hi

    def shift(self, d: float):
        """Move both bounds."""
        self._set_bounds(self.lo + d, self.hi + d)

    def widen(self, k: float):
        """Move bounds apart by k. Negative k narrows."""
        self._set_bounds(self.lo - k, self.hi + k)

    def set_lo(self, x: float):
        """Change the lower bound."""
        self._set_bounds(x, self.hi)

    def _set_bounds(self, lo: float, hi: float):
        """Change bounds only if the invariant holds."""
        if lo > hi:
            raise InvariantError(lo, hi)

        self._lo = lo
        self._hi = hi


def demo() -> None:
    # shift and widen
    interval = Interval(1, 3)
    interval.shift(1)
    interval.widen(2)
    print('(interval.lo, interval.hi)', "->", (interval.lo, interval.hi))


# --- тести ---

def test_shift_and_widen():
    interval = Interval(1, 3)

    interval.shift(1)
    interval.widen(2)

    assert (interval.lo, interval.hi) == (0, 6)


@pytest.mark.parametrize("method, value", [("set_lo", 10), ("widen", -5)])
def test_object_is_not_changed_on_error(method, value):
    interval = Interval(1, 3)

    with pytest.raises(InvariantError):
        getattr(interval, method)(value)

    assert (interval.lo, interval.hi) == (1, 3)


def test_incorrect_interval_fails():
    with pytest.raises(InvariantError):
        Interval(2, 1)


if __name__ == "__main__":
    demo()
