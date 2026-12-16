"""Задача 6.10 — Character, Archer, battle, Mage, Warrior."""

from abc import ABC, abstractmethod
from collections.abc import Callable

import pytest


class Character(ABC):
    """Base game character."""

    def __init__(self, damage: int):
        """Create a character."""
        if damage < 0:
            raise ValueError("Damage can't be negative.")

        self.damage = damage

    @abstractmethod
    def attack(self) -> int:
        """Return damage dealt to an enemy."""


class Archer(Character):
    """Character that can miss."""

    def __init__(self, damage: int, dice: Callable[[], bool]):
        """Create an archer. The dice returns True on a hit."""
        super().__init__(damage)
        self.dice = dice

    def attack(self) -> int:
        """Return damage on a hit and zero on a miss."""
        return self.damage if self.dice() else 0


MAX_ROUNDS = 1000


def battle(team: list[Character], hp: int) -> int:
    """Return number of rounds needed to defeat the enemy."""
    rounds = 0

    while hp > 0:
        if rounds == MAX_ROUNDS:
            raise RuntimeError("The team can't defeat the enemy.")

        hp -= sum(character.attack() for character in team)
        rounds += 1

    return rounds


class Mage(Character):
    """Character that spends mana to attack."""

    MANA_COST = 10
    WEAKNESS = 4

    def __init__(self, damage: int, mana: int):
        """Create a mage."""
        super().__init__(damage)
        self.mana = mana

    def attack(self) -> int:
        """Hit with full damage, or weakly without mana."""
        if self.mana < self.MANA_COST:
            return self.damage // self.WEAKNESS

        self.mana -= self.MANA_COST

        return self.damage


class Warrior(Character):
    """Character with a constant damage."""

    def attack(self) -> int:
        """Hit with full damage."""
        return self.damage


def demo() -> None:
    # mage is weak without mana
    mage = Mage(40, 10)
    print('mage.attack()', "->", mage.attack())
    print('mage.attack()', "->", mage.attack())

    # archer uses dice
    print('Archer(10, lambda: True).attack()', "->", Archer(10, lambda: True).attack())
    print('Archer(10, lambda: False).attack()', "->", Archer(10, lambda: False).attack())

    # battle rounds
    print('battle([Warrior(10), Warrior(5)], 40)', "->", battle([Warrior(10), Warrior(5)], 40))


# --- тести ---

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


if __name__ == "__main__":
    demo()
