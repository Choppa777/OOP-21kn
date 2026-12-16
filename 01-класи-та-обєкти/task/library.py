"""Задача 1.10 — клас Library (використовує Book з задачі 1.4)."""

from book import Book


class Library:
    """Бібліотека, що зберігає список книг."""

    def __init__(self) -> None:
        self.books: list[Book] = []

    def add(self, book: Book) -> None:
        """Додає книгу до бібліотеки."""
        self.books.append(book)

    def find(self, author: str) -> list[Book]:
        """Повертає список книг заданого автора."""
        return [b for b in self.books if b.author == author]

    def total_pages(self) -> int:
        """Сумарна кількість сторінок усіх книг."""
        return sum(b.pages for b in self.books)

    def longest(self) -> Book | None:
        """Книга з найбільшою кількістю сторінок або None."""
        if not self.books:
            return None
        return max(self.books, key=lambda b: b.pages)

    def __repr__(self) -> str:
        return f"Library({len(self.books)} books)"


def demo() -> None:
    lib = Library()
    lib.add(Book("Кобзар", "Шевченко", 320))
    lib.add(Book("Катерина", "Шевченко", 80))
    lib.add(Book("Енеїда", "Котляревський", 180))

    found = lib.find("Шевченко")
    print("Шевченко:", [b.title for b in found])
    print("total pages:", lib.total_pages())
    longest = lib.longest()
    print("longest:", longest.title if longest else None)


# --- тести ---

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
    # max повертає перший з максимальним значенням
    assert lib.longest().title == "First"


def test_multiple_same_author() -> None:
    lib = Library()
    for i in range(5):
        lib.add(Book(f"Book{i}", "Same", 100 + i))
    found = lib.find("Same")
    assert len(found) == 5
    assert lib.total_pages() == 100+101+102+103+104


if __name__ == "__main__":
    demo()
