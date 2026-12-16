"""Тести до задачі 12.10."""

import pytest

from task_12_10 import BookingController, BookingRepository, Standard, Vip, Session


def create_controller():
    repository = BookingRepository()

    return BookingController(Session(10, 100), repository), repository


def test_successful_booking():
    controller, repository = create_controller()

    answer = controller.book(1, Vip())

    assert answer == {"ok": True, "seat": 1, "price": 150}
    assert len(repository.all()) == 1


def test_taken_seat():
    controller, repository = create_controller()
    controller.book(1, Standard())

    answer = controller.book(1, Standard())

    assert answer == {"ok": False, "error": "Seat is already taken."}
    assert len(repository.all()) == 1


@pytest.mark.parametrize("seat", [0, 11])
def test_missing_seat(seat):
    controller, _ = create_controller()

    assert not controller.book(seat, Standard())["ok"]
