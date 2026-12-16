"""Задача 1.6 — клас LightSwitch."""


class LightSwitch:
    """Вимикач світла зі станом і лічильником перемикань."""

    def __init__(self, is_on: bool = False) -> None:
        self._is_on = is_on
        self._switches = 0

    def toggle(self) -> None:
        """Перемикає стан і збільшує лічильник."""
        self._is_on = not self._is_on
        self._switches += 1

    def is_on(self) -> bool:
        """Чи увімкнено."""
        return self._is_on

    def switches(self) -> int:
        """Кількість перемикань."""
        return self._switches

    def __repr__(self) -> str:
        state = "on" if self._is_on else "off"
        return f"LightSwitch({state}, switches={self._switches})"


def demo() -> None:
    s1 = LightSwitch()
    s2 = LightSwitch(is_on=True)
    s1.toggle()
    s1.toggle()
    s2.toggle()
    print(s1)
    print(s2)


# --- тести ---

def test_default_off() -> None:
    s = LightSwitch()
    assert not s.is_on()
    assert s.switches() == 0


def test_initial_on() -> None:
    s = LightSwitch(is_on=True)
    assert s.is_on()
    assert s.switches() == 0


def test_toggle_once() -> None:
    s = LightSwitch()
    s.toggle()
    assert s.is_on()
    assert s.switches() == 1


def test_toggle_twice() -> None:
    s = LightSwitch()
    s.toggle()
    s.toggle()
    assert not s.is_on()
    assert s.switches() == 2


def test_multiple_toggles() -> None:
    s = LightSwitch()
    for _ in range(5):
        s.toggle()
    assert s.is_on()
    assert s.switches() == 5


def test_from_on_to_off() -> None:
    s = LightSwitch(is_on=True)
    s.toggle()
    assert not s.is_on()
    assert s.switches() == 1


def test_independence() -> None:
    a = LightSwitch()
    b = LightSwitch()
    a.toggle()
    assert a.is_on() and a.switches() == 1
    assert not b.is_on() and b.switches() == 0


if __name__ == "__main__":
    demo()
