"""Тести до задачі 12.4."""

from task_12_4 import Address, City, Customer, Shipping


def create_customer(city: str) -> Customer:
    return Customer(Address(City(city)))


def test_city_name_is_delegated():
    assert create_customer("Київ").city_name() == "Київ"


def test_cost():
    assert Shipping().cost(create_customer("Київ")) == 50
    assert Shipping().cost(create_customer("Суми")) == 100


def test_works_with_any_object_with_city_name():
    class Warehouse:
        def city_name(self):
            return "Львів"

    assert Shipping().cost(Warehouse()) == 70
