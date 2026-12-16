"""Задача 12.10 — Booking, BookingError, BookingRepository, PriceRule, Standard…"""

from abc import ABC, abstractmethod
from dataclasses import dataclass

import pytest


@dataclass(frozen=True)
class Booking:
    """Information Expert: stores the booked seat and its price."""

    seat: int
    price: float


class BookingError(Exception):
    """Protected Variations: one error type for every booking failure."""

    def __init__(self, message: str):
        """Remember the reason of a failure."""
        super().__init__(message)
        self.message = message


class BookingRepository:
    """Pure Fabrication: stores bookings."""

    def __init__(self):
        """Create an empty repository."""
        self._bookings: list[Booking] = []

    def save(self, booking: Booking):
        """Save a booking."""
        self._bookings.append(booking)

    def all(self) -> tuple[Booking, ...]:
        """Return all bookings."""
        return tuple(self._bookings)


class PriceRule(ABC):
    """Polymorphism: each rule calculates the price in its way."""

    @abstractmethod
    def apply(self, price: float) -> float:
        """Return the final price."""


class Standard(PriceRule):
    """Polymorphism: usual price."""

    def apply(self, price: float) -> float:
        """Keep the price."""
        return price


class Vip(PriceRule):
    """Polymorphism: price of a VIP seat."""

    MULTIPLIER = 1.5

    def apply(self, price: float) -> float:
        """Increase the price."""
        return price * self.MULTIPLIER


class Session:
    """Information Expert and Creator: knows seats, makes bookings."""

    def __init__(self, seats: int, price: float):
        """Create a session with seats numbered from 1."""
        if seats <= 0 or price < 0:
            raise ValueError("Incorrect seats or price.")

        self._free_seats = set(range(1, seats + 1))
        self._seats = seats
        self._price = price

    def book(self, seat: int, rule: PriceRule) -> Booking:
        """Take a free seat."""
        if not 1 <= seat <= self._seats:
            raise BookingError("Seat doesn't exist.")

        if seat not in self._free_seats:
            raise BookingError("Seat is already taken.")

        self._free_seats.remove(seat)

        return Booking(seat, rule.apply(self._price))


# Responsibility       | Class             | GRASP principle
# ---------------------+-------------------+-------------------
# Know free seats      | Session           | Information Expert
# Create a booking     | Session           | Creator
# Calculate the price  | Standard, Vip     | Polymorphism
# Keep booking data    | Booking           | Information Expert
# Store bookings       | BookingRepository | Pure Fabrication
# Handle a request     | BookingController | Controller


class BookingController:
    """Controller: handles requests and returns answers."""

    def __init__(self, session: Session, repository: BookingRepository):
        """Create a controller."""
        self._session = session
        self._repository = repository

    def book(self, seat: int, rule: PriceRule) -> dict:
        """Book a seat and describe the result."""
        try:
            booking = self._session.book(seat, rule)
        except BookingError as error:
            return {"ok": False, "error": error.message}

        self._repository.save(booking)

        return {"ok": True, "seat": booking.seat, "price": booking.price}


def demo() -> None:
    # successful booking
    controller, repository = create_controller()
    answer = controller.book(1, Vip())
    print('answer', "->", answer)
    print('len(repository.all())', "->", len(repository.all()))

    # taken seat
    controller, repository = create_controller()
    controller.book(1, Standard())
    answer = controller.book(1, Standard())
    print('answer', "->", answer)
    print('len(repository.all())', "->", len(repository.all()))


# --- тести ---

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


if __name__ == "__main__":
    demo()
