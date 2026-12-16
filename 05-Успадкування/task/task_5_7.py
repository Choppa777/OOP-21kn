"""Задача 5.7 — Mover, Flyer, Swimmer, Walker, Duck."""


class Mover:
    """End of the move() chain."""

    def move(self) -> list[str]:
        return []


class Flyer(Mover):
    """Mover that can fly."""

    def move(self) -> list[str]:
        return ["fly", *super().move()]


class Swimmer(Mover):
    """Mover that can swim."""

    def move(self) -> list[str]:
        return ["swim", *super().move()]


class Walker(Mover):
    """Mover that can walk."""

    def move(self) -> list[str]:
        return ["walk", *super().move()]


class Duck(Flyer, Swimmer, Walker):
    """Duck moves in every way of its parents."""


def demo() -> None:
    # move returns all ways
    print('Duck().move()', "->", Duck().move())

    # mro order
    print('Duck.__mro__[1:4]', "->", Duck.__mro__[1:4])

    # duck is every parent
    print('isinstance(Duck(), (Flyer, Swimmer, Walker))', "->", isinstance(Duck(), (Flyer, Swimmer, Walker)))
    print('isinstance(Duck(), Swimmer)', "->", isinstance(Duck(), Swimmer))


# --- тести ---

def test_move_returns_all_ways():
    assert Duck().move() == ["fly", "swim", "walk"]


def test_mro_order():
    assert Duck.__mro__[1:4] == (Flyer, Swimmer, Walker)


def test_duck_is_every_parent():
    assert isinstance(Duck(), (Flyer, Swimmer, Walker))
    assert isinstance(Duck(), Swimmer)


if __name__ == "__main__":
    demo()
