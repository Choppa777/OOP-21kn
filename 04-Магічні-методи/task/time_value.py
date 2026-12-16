"""Тема 04 — Time."""

from functools import total_ordering

import pytest


SECONDS_IN_MINUTE = 60
SECONDS_IN_HOUR = 3600


@total_ordering
class Time:
    """Duration in hours, minutes and seconds."""

    def __init__(self, hours: int = 0, minutes: int = 0, seconds: int = 0):
        if hours < 0 or minutes < 0 or seconds < 0:
            raise ValueError("Time can't be negative.")

        self._total = (hours * SECONDS_IN_HOUR
                       + minutes * SECONDS_IN_MINUTE + seconds)

    @property
    def hours(self) -> int:
        return self._total // SECONDS_IN_HOUR

    @property
    def minutes(self) -> int:
        return self._total % SECONDS_IN_HOUR // SECONDS_IN_MINUTE

    @property
    def seconds(self) -> int:
        return self._total % SECONDS_IN_MINUTE

    def __add__(self, other):
        if not isinstance(other, Time):
            return NotImplemented

        return Time(seconds=self._total + other._total)

    def __sub__(self, other):
        if not isinstance(other, Time):
            return NotImplemented

        return Time(seconds=max(self._total - other._total, 0))

    def __eq__(self, other):
        if not isinstance(other, Time):
            return NotImplemented

        return self._total == other._total

    def __lt__(self, other):
        if not isinstance(other, Time):
            return NotImplemented

        return self._total < other._total

    def __hash__(self):
        return hash(self._total)

    def __str__(self):
        return f"{self.hours:02d}:{self.minutes:02d}:{self.seconds:02d}"

    def __repr__(self):
        return f"Time({self.hours}, {self.minutes}, {self.seconds})"


def demo() -> None:
    # time is normalized
    print('str(Time(0, 61, 61))', "->", str(Time(0, 61, 61)))

    # subtract does not go below zero
    print('Time(0, 1) - Time(1)', "->", Time(0, 1) - Time(1))

    # add compare and hash
    print('Time(0, 30) + Time(0, 30)', "->", Time(0, 30) + Time(0, 30))
    print('Time(1)', "->", Time(1))
    print('hash(Time(0, 60))', "->", hash(Time(0, 60)))


# --- тести ---

def test_time_is_normalized():
    assert str(Time(0, 61, 61)) == "01:02:01"


def test_subtract_does_not_go_below_zero():
    assert Time(0, 1) - Time(1) == Time()


def test_add_compare_and_hash():
    assert Time(0, 30) + Time(0, 30) == Time(1)
    assert Time(1) > Time(0, 59)
    assert hash(Time(0, 60)) == hash(Time(1))


def test_negative_time_fails():
    with pytest.raises(ValueError):
        Time(-1)


if __name__ == "__main__":
    demo()
