"""Тести до задачі 11.1."""

import pytest

from task_11_1 import Book, Library, LibraryError, Member


@pytest.fixture
def library():
    library = Library()
    library.add_book(Book("Kobzar"))

    return library


def register(library: Library) -> Member:
    member = Member("Ivan")
    library.register(member)

    return member


def test_lend(library):
    member = register(library)

    loan = library.lend(member, "Kobzar")

    assert loan.member is member
    assert not loan.book.available


def test_lent_book_cannot_be_lent_again(library):
    member = register(library)
    library.lend(member, "Kobzar")

    with pytest.raises(LibraryError):
        library.lend(member, "Kobzar")


def test_unknown_member_fails(library):
    with pytest.raises(LibraryError):
        library.lend(Member("Petro"), "Kobzar")


def test_return_book(library):
    loan = library.lend(register(library), "Kobzar")

    library.return_book(loan)

    assert loan.book.available
    with pytest.raises(LibraryError):
        library.return_book(loan)
