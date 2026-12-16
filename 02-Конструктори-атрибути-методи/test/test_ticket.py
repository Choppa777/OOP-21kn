"""Тести для Ticket (тема 02)."""

from ticket import Ticket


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
