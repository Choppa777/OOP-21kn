"""Тести для Product (задача 1.8)."""

from product import Product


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
