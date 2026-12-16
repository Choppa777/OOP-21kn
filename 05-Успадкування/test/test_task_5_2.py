"""Тести до задачі 5.2."""

from task_5_2 import Bike, Car, Truck, Vehicle


def test_wheels():
    assert Car("A", 1).wheels() == 4
    assert Bike("B", 1).wheels() == 2
    assert Truck("C", 1, 1).wheels() == 6


def test_truck_describe_has_capacity():
    description = Truck("MAN", 90, 20).describe()

    assert description == "Truck: MAN, 90 km/h, 6 wheels, 20 t"


def test_car_is_vehicle():
    assert isinstance(Car("A", 1), Vehicle)
