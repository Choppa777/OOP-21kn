"""Задача 7.4 — Vehicle, Bicycle, Car, Plane."""

from abc import ABC, abstractmethod

import pytest


class Vehicle(ABC):
    """Abstract vehicle."""

    @property
    @abstractmethod
    def max_speed(self) -> float:
        """Maximum speed in km/h."""

    def travel_time(self, km: float) -> float:
        if km < 0:
            raise ValueError("Distance can't be negative.")

        return km / self.max_speed


class Bicycle(Vehicle):
    """Bicycle with a maximum speed of 20 km/h."""

    @property
    def max_speed(self) -> float:
        return 20


class Car(Vehicle):
    """Car with a maximum speed of 180 km/h."""

    @property
    def max_speed(self) -> float:
        return 180


class Plane(Vehicle):
    """Plane with a maximum speed of 900 km/h."""

    @property
    def max_speed(self) -> float:
        return 900


def demo() -> None:
    print("Демо відсутнє: поведінку див. у тестах нижче.")


# --- тести ---

def test_cannot_create_vehicle():
    with pytest.raises(TypeError):
        Vehicle()


@pytest.mark.parametrize("vehicle, hours", [
    (Car(), 5), (Bicycle(), 45), (Plane(), 1),
])
def test_travel_time(vehicle, hours):
    assert vehicle.travel_time(900) == hours


def test_negative_distance_fails():
    with pytest.raises(ValueError):
        Car().travel_time(-1)


if __name__ == "__main__":
    demo()
