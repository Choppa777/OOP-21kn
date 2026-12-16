"""Задача 1.8 — клас Product."""


class Product:
    """Товар із назвою, ціною та знижкою у відсотках."""

    def __init__(self, name: str, price: float, discount: float = 0.0) -> None:
        if price < 0:
            raise ValueError("price must be non-negative")
        self.name = name
        self.price = float(price)
        self.set_discount(discount)

    def final_price(self) -> float:
        """Ціна зі знижкою."""
        return self.price * (1 - self.discount / 100)

    def set_discount(self, p: float) -> None:
        """Встановлює знижку 0..100 %."""
        if not 0 <= p <= 100:
            raise ValueError("discount must be in [0, 100]")
        self.discount = float(p)

    def total(self, qty: int) -> float:
        """Вартість qty одиниць зі знижкою."""
        if qty < 0:
            raise ValueError("qty must be non-negative")
        return self.final_price() * qty

    def __repr__(self) -> str:
        return f"Product({self.name!r}, {self.price}, discount={self.discount}%)"


def demo() -> None:
    p1 = Product("Ноутбук", 20000, 10)
    p2 = Product("Миша", 500)
    print(p1, "final=", p1.final_price(), "x2=", p1.total(2))
    p2.set_discount(20)
    print(p2, "final=", p2.final_price())


# --- тести ---

def test_final_price_no_discount() -> None:
    p = Product("Item", 100)
    assert p.final_price() == 100.0


def test_final_price_with_discount() -> None:
    p = Product("Item", 100, 10)
    assert p.final_price() == 90.0


def test_full_discount() -> None:
    p = Product("Item", 50, 100)
    assert p.final_price() == 0.0


def test_set_discount() -> None:
    p = Product("Item", 100)
    p.set_discount(25)
    assert p.final_price() == 75.0


def test_total() -> None:
    p = Product("Item", 50, 0)
    assert p.total(3) == 150.0


def test_total_with_discount() -> None:
    p = Product("Item", 100, 20)
    assert p.total(2) == 160.0


def test_total_zero_qty() -> None:
    p = Product("Item", 100)
    assert p.total(0) == 0.0


def test_negative_price_raises() -> None:
    try:
        Product("Bad", -10)
        assert False, "should raise"
    except ValueError:
        pass


def test_invalid_discount_raises() -> None:
    p = Product("Item", 100)
    try:
        p.set_discount(-5)
        assert False, "should raise"
    except ValueError:
        pass
    try:
        p.set_discount(101)
        assert False, "should raise"
    except ValueError:
        pass


def test_negative_qty_raises() -> None:
    p = Product("Item", 100)
    try:
        p.total(-1)
        assert False, "should raise"
    except ValueError:
        pass


if __name__ == "__main__":
    demo()
