"""Тести для Library (задача 1.10)."""

from book import Book
from library import Library


def test_add_and_find() -> None:
    lib = Library()
    lib.add(Book("A", "Author1", 100))
    lib.add(Book("B", "Author2", 200))
    lib.add(Book("C", "Author1", 50))
    found = lib.find("Author1")
    assert len(found) == 2
    assert {b.title for b in found} == {"A", "C"}


def test_find_no_match() -> None:
    lib = Library()
    lib.add(Book("A", "Author1", 100))
    assert lib.find("Unknown") == []


def test_total_and_longest() -> None:
    lib = Library()
    lib.add(Book("Short", "X", 50))
    lib.add(Book("Long", "Y", 300))
    assert lib.total_pages() == 350
    assert lib.longest().title == "Long"


def test_empty() -> None:
    lib = Library()
    assert lib.find("Anyone") == []
    assert lib.total_pages() == 0
    assert lib.longest() is None


def test_single_book() -> None:
    lib = Library()
    lib.add(Book("Only", "Author", 120))
    assert lib.total_pages() == 120
    assert lib.longest().title == "Only"
    assert len(lib.find("Author")) == 1


def test_longest_tie() -> None:
    lib = Library()
    lib.add(Book("First", "A", 200))
    lib.add(Book("Second", "B", 200))
    assert lib.longest().title == "First"


def test_multiple_same_author() -> None:
    lib = Library()
    for i in range(5):
        lib.add(Book(f"Book{i}", "Same", 100 + i))
    found = lib.find("Same")
    assert len(found) == 5
    assert lib.total_pages() == 100 + 101 + 102 + 103 + 104
