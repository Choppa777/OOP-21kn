"""Задача 5.2 — Vehicle, Bike, Car, Truck."""


class Vehicle:
    """Base vehicle with a brand and a speed."""

    def __init__(self, brand: str, speed: float):
        if speed < 0:
            raise ValueError("Speed can't be negative.")

        self.brand = brand
        self.speed = speed

    def wheels(self) -> int:
        return 0

    def describe(self) -> str:
        return f"{self.brand}, {self.speed} km/h, {self.wheels()} wheels"


class Bike(Vehicle):
    """Vehicle with two wheels."""

    def wheels(self) -> int:
        return 2

    def describe(self) -> str:
        return f"Bike: {super().describe()}"


class Car(Vehicle):
    """Vehicle with four wheels."""

    def wheels(self) -> int:
        return 4

    def describe(self) -> str:
        return f"Car: {super().describe()}"


class Truck(Vehicle):
    """Vehicle with six wheels that carries cargo."""

    def __init__(self, brand: str, speed: float, capacity: float):
        super().__init__(brand, speed)

        if capacity < 0:
            raise ValueError("Capacity can't be negative.")

        self.capacity = capacity

    def wheels(self) -> int:
        return 6

    def describe(self) -> str:
        return f"Truck: {super().describe()}, {self.capacity} t"


def demo() -> None:
    # wheels
    print("Car('A', 1).wheels()", "->", Car('A', 1).wheels())
    print("Bike('B', 1).wheels()", "->", Bike('B', 1).wheels())
    print("Truck('C', 1, 1).wheels()", "->", Truck('C', 1, 1).wheels())

    # truck describe has capacity
    description = Truck('MAN', 90, 20).describe()
    print('description', "->", description)

    # car is vehicle
    print("isinstance(Car('A', 1), Vehicle)", "->", isinstance(Car('A', 1), Vehicle))


# --- тести ---

def test_wheels():
    assert Car("A", 1).wheels() == 4
    assert Bike("B", 1).wheels() == 2
    assert Truck("C", 1, 1).wheels() == 6


def test_truck_describe_has_capacity():
    description = Truck("MAN", 90, 20).describe()

    assert description == "Truck: MAN, 90 km/h, 6 wheels, 20 t"


def test_car_is_vehicle():
    assert isinstance(Car("A", 1), Vehicle)


if __name__ == "__main__":
    demo()
