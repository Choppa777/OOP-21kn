"""Тести для Ticket (задача 2.6)."""

from ticket import Ticket


def setup_function() -> None:
    Ticket.reset()


def test_unique_ids() -> None:
    t1 = Ticket()
    t2 = Ticket()
    t3 = Ticket()
    assert t1.id == 1
    assert t2.id == 2
    assert t3.id == 3


def test_created() -> None:
    assert Ticket.created() == 0
    Ticket("a")
    Ticket("b")
    assert Ticket.created() == 2


def test_event() -> None:
    t = Ticket("concert")
    assert t.event == "concert"


def test_default_event() -> None:
    t = Ticket()
    assert t.event == "general"


def test_reset() -> None:
    Ticket()
    Ticket()
    Ticket.reset()
    assert Ticket.created() == 0
    t = Ticket()
    assert t.id == 1
