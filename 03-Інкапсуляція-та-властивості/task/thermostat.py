"""Тема 03 — Thermostat."""

import pytest


class Thermostat:
    """Keeps the target temperature inside the allowed range."""

    def __init__(self, min_t: float, max_t: float, target: float):
        """Create a thermostat."""
        if min_t > max_t:
            raise ValueError("Minimum can't be greater than maximum.")

        self._min_t = min_t
        self._max_t = max_t
        self.target = target

    @property
    def target(self) -> float:
        """Target temperature."""
        return self._target

    @target.setter
    def target(self, value: float):
        """Set target temperature, clamped to the range."""
        self._target = max(self._min_t, min(value, self._max_t))

    def heating_needed(self, current: float) -> bool:
        """Check whether it is colder than the target."""
        return current < self.target


def demo() -> None:
    # heating needed
    thermostat = Thermostat(10, 30, 22)
    print('thermostat.heating_needed(18)', "->", thermostat.heating_needed(18))
    print('thermostat.heating_needed(22)', "->", thermostat.heating_needed(22))


# --- тести ---

@pytest.mark.parametrize("value, expected", [(5, 10), (20, 20), (40, 30)])
def test_target_is_clamped(value, expected):
    assert Thermostat(10, 30, value).target == expected


def test_heating_needed():
    thermostat = Thermostat(10, 30, 22)

    assert thermostat.heating_needed(18)
    assert not thermostat.heating_needed(22)


def test_incorrect_range_fails():
    with pytest.raises(ValueError):
        Thermostat(30, 10, 20)


if __name__ == "__main__":
    demo()
