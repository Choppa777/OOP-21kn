"""Тести до задачі 6.10."""

import pytest

from task_6_10 import Archer, battle, Mage, Warrior


def test_mage_is_weak_without_mana():
    mage = Mage(40, 10)

    assert mage.attack() == 40
    assert mage.attack() == 10


def test_archer_uses_dice():
    assert Archer(10, lambda: True).attack() == 10
    assert Archer(10, lambda: False).attack() == 0


def test_battle_rounds():
    assert battle([Warrior(10), Warrior(5)], 40) == 3


def test_battle_without_damage_fails():
    with pytest.raises(RuntimeError):
        battle([], 10)
