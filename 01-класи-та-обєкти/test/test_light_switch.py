"""Тести для LightSwitch (задача 1.6)."""

from light_switch import LightSwitch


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
