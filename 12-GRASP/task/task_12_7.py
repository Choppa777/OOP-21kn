"""Задача 12.7 — Invoice, InvoiceRepository."""

from dataclasses import dataclass


@dataclass(frozen=True)
class Invoice:
    """Information Expert: stores only data of an invoice."""

    number: int
    amount: float


class InvoiceRepository:
    """Pure Fabrication: saves invoices, so Invoice doesn't have to."""

    def __init__(self):
        """Create an empty repository."""
        self._invoices: dict[int, Invoice] = {}

    def save(self, invoice: Invoice):
        """Save an invoice or replace one with the same number."""
        self._invoices[invoice.number] = invoice

    def find(self, number: int) -> Invoice | None:
        """Return an invoice or None."""
        return self._invoices.get(number)

    def total_amount(self) -> float:
        """Return sum of all invoices."""
        return sum(invoice.amount for invoice in self._invoices.values())


def demo() -> None:
    # save and find
    repository = InvoiceRepository()
    invoice = Invoice(1, 100)
    repository.save(invoice)
    print('repository.find(1)', "->", repository.find(1))
    print('repository.find(2)', "->", repository.find(2))

    # save replaces same number
    repository = InvoiceRepository()
    repository.save(Invoice(1, 100))
    repository.save(Invoice(1, 300))
    print('repository.total_amount()', "->", repository.total_amount())

    # total amount
    repository = InvoiceRepository()
    repository.save(Invoice(1, 100))
    repository.save(Invoice(2, 50))
    print('repository.total_amount()', "->", repository.total_amount())


# --- тести ---

def test_save_and_find():
    repository = InvoiceRepository()
    invoice = Invoice(1, 100)

    repository.save(invoice)

    assert repository.find(1) == invoice
    assert repository.find(2) is None


def test_save_replaces_same_number():
    repository = InvoiceRepository()
    repository.save(Invoice(1, 100))

    repository.save(Invoice(1, 300))

    assert repository.total_amount() == 300


def test_total_amount():
    repository = InvoiceRepository()
    repository.save(Invoice(1, 100))
    repository.save(Invoice(2, 50))

    assert repository.total_amount() == 150


if __name__ == "__main__":
    demo()
