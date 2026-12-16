"""Тема 02 — Ticket."""


class Ticket:
    """Ticket with a unique increasing id."""

    _created = 0

    def __init__(self):
        """Create a ticket with the next id."""
        Ticket._created += 1
        self.id = Ticket._created

    @classmethod
    def created(cls) -> int:
        """Return number of created tickets."""
        return cls._created


def demo() -> None:
    # ids are unique
    print('Ticket().id', "->", Ticket().id)

    # ids increase
    first = Ticket()
    second = Ticket()
    print('second.id', "->", second.id)

    # created counts tickets
    before = Ticket.created()
    Ticket()
    print('Ticket.created()', "->", Ticket.created())


# --- тести ---

def test_ids_are_unique():
    assert Ticket().id != Ticket().id


def test_ids_increase():
    first = Ticket()
    second = Ticket()

    assert second.id == first.id + 1


def test_created_counts_tickets():
    before = Ticket.created()

    Ticket()

    assert Ticket.created() == before + 1


if __name__ == "__main__":
    demo()
