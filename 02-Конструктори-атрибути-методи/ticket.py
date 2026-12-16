"""Задача 2.6 — клас Ticket."""


class Ticket:
    """Квиток з автоматичним унікальним id."""

    _next_id: int = 1
    _created: int = 0

    def __init__(self, event: str = "general") -> None:
        """Створює квиток і присвоює унікальний id."""
        self.event = event
        self.id = Ticket._next_id
        Ticket._next_id += 1
        Ticket._created += 1

    @classmethod
    def created(cls) -> int:
        """Кількість створених квитків."""
        return cls._created

    @classmethod
    def reset(cls) -> None:
        """Скидає лічильники (для тестів)."""
        cls._next_id = 1
        cls._created = 0

    def __repr__(self) -> str:
        return f"Ticket(id={self.id}, event={self.event!r})"


def demo() -> None:
    Ticket.reset()
    t1 = Ticket("concert")
    t2 = Ticket("theatre")
    t3 = Ticket()
    print(t1)
    print(t2)
    print(t3)
    print("created:", Ticket.created())


if __name__ == "__main__":
    demo()
