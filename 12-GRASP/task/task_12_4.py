"""Задача 12.4 — City, Address, Customer, Shipping."""


class City:
    """Information Expert: knows its name."""

    def __init__(self, name: str):
        """Create a city."""
        self._name = name

    def city_name(self) -> str:
        """Return name of the city."""
        return self._name


class Address:
    """Low Coupling: hides City behind city_name()."""

    def __init__(self, city: City):
        """Create an address."""
        self._city = city

    def city_name(self) -> str:
        """Return name of the city."""
        return self._city.city_name()


class Customer:
    """Low Coupling: clients don't need to know about Address."""

    def __init__(self, address: Address):
        """Create a customer."""
        self._address = address

    def city_name(self) -> str:
        """Return city of the customer."""
        return self._address.city_name()


class Shipping:
    """Low Coupling: depends only on the city_name() method."""

    CITY_COSTS = {"Київ": 50, "Львів": 70}
    DEFAULT_COST = 100

    def cost(self, customer) -> int:
        """Return shipping cost to the customer."""
        return self.CITY_COSTS.get(customer.city_name(), self.DEFAULT_COST)


def demo() -> None:
    # city name is delegated
    print("create_customer('Київ').city_name()", "->", create_customer('Київ').city_name())

    # cost
    print("Shipping().cost(create_customer('Київ'))", "->", Shipping().cost(create_customer('Київ')))
    print("Shipping().cost(create_customer('Суми'))", "->", Shipping().cost(create_customer('Суми')))


# --- тести ---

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


if __name__ == "__main__":
    demo()
