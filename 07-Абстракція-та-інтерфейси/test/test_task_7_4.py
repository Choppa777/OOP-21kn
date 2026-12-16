"""Тести до задачі 7.4."""

import pytest

from task_7_4 import Bicycle, Car, Plane, Vehicle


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
