"""Тести для Pizza (тема 02)."""

from pizza import Pizza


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
