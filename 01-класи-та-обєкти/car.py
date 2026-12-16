"""Задача 1.9 — клас Car."""


class Car:
    """Автомобіль з баком, пальним і витратою."""

    def __init__(
        self,
        brand: str,
        tank_capacity: float,
        fuel_level: float,
        consumption: float,
    ) -> None:
        if tank_capacity <= 0:
            raise ValueError("tank_capacity must be positive")
        if consumption <= 0:
            raise ValueError("consumption must be positive")
        if not 0 <= fuel_level <= tank_capacity:
            raise ValueError("fuel_level out of range")
        self.brand = brand
        self.tank_capacity = float(tank_capacity)
        self.fuel_level = float(fuel_level)
        self.consumption = float(consumption)  # л / 100 км

    def refuel(self, liters: float) -> None:
        """Заправляє (не більше місткості бака)."""
        if liters < 0:
            raise ValueError("liters must be non-negative")
        self.fuel_level = min(self.tank_capacity, self.fuel_level + liters)

    def drive(self, km: float) -> float:
        """Їде до km км, повертає фактично пройдену відстань."""
        if km < 0:
            raise ValueError("km must be non-negative")
        max_km = self.range_left()
        actual = min(km, max_km)
        self.fuel_level -= (actual / 100) * self.consumption
        return actual

    def range_left(self) -> float:
        """Скільки км ще можна проїхати."""
        return (self.fuel_level / self.consumption) * 100

    def __repr__(self) -> str:
        return (
            f"Car({self.brand!r}, fuel={self.fuel_level:.1f}/"
            f"{self.tank_capacity}, cons={self.consumption})"
        )


def demo() -> None:
    c1 = Car("Toyota", 50, 20, 8)
    c2 = Car("BMW", 60, 10, 10)
    print(c1, "range=", round(c1.range_left(), 1))
    driven = c1.drive(100)
    print("driven", driven, "km, fuel left=", round(c1.fuel_level, 2))
    c2.refuel(30)
    print(c2)


# --- тести ---

def test_range_and_drive() -> None:
    c = Car("Test", 50, 10, 10)  # 100 км запасу
    assert c.range_left() == 100.0
    driven = c.drive(50)
    assert driven == 50.0
    assert abs(c.fuel_level - 5.0) < 1e-9


def test_drive_limited_by_fuel() -> None:
    c = Car("Test", 50, 5, 10)  # 50 км
    driven = c.drive(100)
    assert driven == 50.0
    assert abs(c.fuel_level) < 1e-9


def test_drive_zero() -> None:
    c = Car("Test", 50, 20, 8)
    assert c.drive(0) == 0.0


def test_refuel_normal() -> None:
    c = Car("Test", 40, 10, 8)
    c.refuel(15)
    assert c.fuel_level == 25.0


def test_refuel_overflow() -> None:
    c = Car("Test", 40, 10, 8)
    c.refuel(50)
    assert c.fuel_level == 40.0


def test_empty_tank_range() -> None:
    c = Car("Test", 50, 0, 10)
    assert c.range_left() == 0.0
    assert c.drive(10) == 0.0


def test_invalid_tank_raises() -> None:
    try:
        Car("Bad", 0, 0, 10)
        assert False, "should raise"
    except ValueError:
        pass


def test_invalid_fuel_raises() -> None:
    try:
        Car("Bad", 50, 60, 10)
        assert False, "should raise"
    except ValueError:
        pass


def test_negative_refuel_raises() -> None:
    c = Car("Test", 50, 10, 8)
    try:
        c.refuel(-5)
        assert False, "should raise"
    except ValueError:
        pass


def test_negative_drive_raises() -> None:
    c = Car("Test", 50, 10, 8)
    try:
        c.drive(-10)
        assert False, "should raise"
    except ValueError:
        pass


if __name__ == "__main__":
    demo()
