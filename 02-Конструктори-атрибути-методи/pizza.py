"""Задача 2.9 — клас Pizza."""


class Pizza:
    """Піца з розміром і добавками. Підтримує ланцюжок add()."""

    _base_prices = {25: 100, 30: 140, 40: 200}

    def __init__(self, size: int = 30, toppings: list | None = None) -> None:
        """Створює піцу. size за замовчуванням 30, toppings — копія списку."""
        if size not in Pizza._base_prices:
            raise ValueError(f"size must be one of {list(Pizza._base_prices)}")
        self.size = size
        self.toppings: list[str] = list(toppings) if toppings else []

    def add(self, topping: str) -> "Pizza":
        """Додає добавку і повертає self (ланцюжок викликів)."""
        self.toppings.append(topping)
        return self

    def price(self) -> float:
        """Базова ціна за розмір + 10 за кожну добавку."""
        return Pizza._base_prices[self.size] + 10 * len(self.toppings)

    def __repr__(self) -> str:
        return f"Pizza(size={self.size}, toppings={self.toppings})"


def demo() -> None:
    p1 = Pizza().add("сир").add("гриби")
    p2 = Pizza(40, ["пепероні"])
    p3 = Pizza(25)
    print(p1, "price=", p1.price())
    print(p2, "price=", p2.price())
    print(p3, "price=", p3.price())
    # перевірка незалежності списків
    p1.add("оливки")
    print("p1 after:", p1.toppings, "| p2:", p2.toppings)


if __name__ == "__main__":
    demo()
