"""Задача 5.10 — Item, Armor, Weapon, Inventory, Potion."""


class Item:
    """Game item with a name and a weight."""

    def __init__(self, name: str, weight: float):
        if weight < 0:
            raise ValueError("Weight can't be negative.")

        self.name = name
        self.weight = weight


class Armor(Item):
    """Item that has defense."""

    def __init__(self, name: str, weight: float, defense: int):
        super().__init__(name, weight)

        if defense < 0:
            raise ValueError("Defense can't be negative.")

        self.defense = defense


class Weapon(Item):
    """Item that has damage."""

    def __init__(self, name: str, weight: float, damage: int):
        super().__init__(name, weight)

        if damage < 0:
            raise ValueError("Damage can't be negative.")

        self.damage = damage


class Inventory:
    """Collection of game items."""

    def __init__(self):
        self._items: list[Item] = []

    def add(self, item: Item):
        self._items.append(item)

    def total_weight(self) -> float:
        return sum(item.weight for item in self._items)

    def of_type(self, cls: type) -> list[Item]:
        return [item for item in self._items if isinstance(item, cls)]

    def strongest_weapon(self) -> Weapon | None:
        return max(self.of_type(Weapon),
                   key=lambda weapon: weapon.damage, default=None)


class Potion(Item):
    """Item that has healing."""

    def __init__(self, name: str, weight: float, healing: int):
        super().__init__(name, weight)

        if healing < 0:
            raise ValueError("Healing can't be negative.")

        self.healing = healing


def demo() -> None:
    # total weight
    inventory = Inventory()
    inventory.add(Potion('Potion', 1, 10))
    inventory.add(Armor('Shield', 5, 20))
    print('inventory.total_weight()', "->", inventory.total_weight())

    # of type
    inventory = Inventory()
    potion = Potion('Potion', 1, 10)
    inventory.add(potion)
    inventory.add(Weapon('Sword', 3, 15))
    print('inventory.of_type(Potion)', "->", inventory.of_type(Potion))
    print('isinstance(potion, Item)', "->", isinstance(potion, Item))

    # strongest weapon
    inventory = Inventory()
    print('inventory.strongest_weapon()', "->", inventory.strongest_weapon())
    axe = Weapon('Axe', 4, 25)
    inventory.add(Weapon('Sword', 3, 15))
    inventory.add(axe)
    print('inventory.strongest_weapon()', "->", inventory.strongest_weapon())


# --- тести ---

def test_total_weight():
    inventory = Inventory()
    inventory.add(Potion("Potion", 1, 10))
    inventory.add(Armor("Shield", 5, 20))

    assert inventory.total_weight() == 6


def test_of_type():
    inventory = Inventory()
    potion = Potion("Potion", 1, 10)
    inventory.add(potion)
    inventory.add(Weapon("Sword", 3, 15))

    assert inventory.of_type(Potion) == [potion]
    assert isinstance(potion, Item)


def test_strongest_weapon():
    inventory = Inventory()
    assert inventory.strongest_weapon() is None

    axe = Weapon("Axe", 4, 25)
    inventory.add(Weapon("Sword", 3, 15))
    inventory.add(axe)

    assert inventory.strongest_weapon() is axe


if __name__ == "__main__":
    demo()
