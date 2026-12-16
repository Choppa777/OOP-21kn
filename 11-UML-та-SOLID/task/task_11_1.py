"""Задача 11.1 — Book, LibraryError, Member, Loan, Library."""

from dataclasses import dataclass

import pytest


class Book:
    """Book that can be lent."""

    def __init__(self, title: str):
        self.title = title
        self._available = True

    @property
    def available(self) -> bool:
        return self._available

    def mark_lent(self):
        self._available = False

    def mark_returned(self):
        self._available = True


class LibraryError(Exception):
    """Operation of a library is impossible."""


class Member:
    """Reader of a library."""

    def __init__(self, name: str):
        self.name = name


@dataclass(frozen=True)
class Loan:
    """Record about a lent book."""

    member: Member
    book: Book


class Library:
    """Aggregates books and members, owns the loans."""

    def __init__(self):
        self._books: list[Book] = []
        self._members: list[Member] = []
        self._loans: list[Loan] = []

    def add_book(self, book: Book):
        self._books.append(book)

    def register(self, member: Member):
        self._members.append(member)

    def lend(self, member: Member, title: str) -> Loan:
        if member not in self._members:
            raise LibraryError("Member is not registered.")

        loan = Loan(member, self._find_available(title))
        loan.book.mark_lent()
        self._loans.append(loan)

        return loan

    def return_book(self, loan: Loan):
        if loan not in self._loans:
            raise LibraryError("There is no such loan.")

        self._loans.remove(loan)
        loan.book.mark_returned()

    def _find_available(self, title: str) -> Book:
        for book in self._books:
            if book.title == title and book.available:
                return book

        raise LibraryError("There is no available book.")


def demo() -> None:
    print("Демо відсутнє: поведінку див. у тестах нижче.")


# --- тести ---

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


if __name__ == "__main__":
    demo()
