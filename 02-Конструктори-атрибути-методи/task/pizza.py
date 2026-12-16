"""Тема 02 — Pizza."""


class Pizza:
    """Pizza with a size and toppings."""

    PRICE_PER_CM = 5
    TOPPING_PRICE = 10

    def __init__(self, size: int = 30, toppings: list[str] | None = None):
        """Create a pizza with its own list of toppings."""
        if size <= 0:
            raise ValueError("Size must be positive.")

        self.size = size
        self.toppings = list(toppings or [])

    def add(self, topping: str) -> "Pizza":
        """Add a topping and return the same pizza."""
        self.toppings.append(topping)

        return self

    def price(self) -> int:
        """Return price of the size plus price of toppings."""
        base_price = self.size * self.PRICE_PER_CM

        return base_price + len(self.toppings) * self.TOPPING_PRICE


def demo() -> None:
    # price includes toppings
    pizza = Pizza(30).add('cheese').add('ham')
    print('pizza.price()', "->", pizza.price())

    # add returns same object
    pizza = Pizza()
    print("pizza.add('cheese')", "->", pizza.add('cheese'))

    # pizzas do not share toppings
    first = Pizza()
    second = Pizza()
    first.add('cheese')
    print('second.toppings', "->", second.toppings)


# --- тести ---

def test_price_includes_toppings():
    pizza = Pizza(30).add("cheese").add("ham")

    assert pizza.price() == 170


def test_add_returns_same_object():
    pizza = Pizza()

    assert pizza.add("cheese") is pizza


def test_pizzas_do_not_share_toppings():
    first = Pizza()
    second = Pizza()

    first.add("cheese")

    assert second.toppings == []


if __name__ == "__main__":
    demo()
