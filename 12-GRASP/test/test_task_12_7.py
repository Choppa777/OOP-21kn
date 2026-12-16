"""Тести до задачі 12.7."""

from task_12_7 import Invoice, InvoiceRepository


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
