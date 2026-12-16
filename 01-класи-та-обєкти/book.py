"""Задача 1.4 — клас Book."""


class Book:
    """Книга з назвою, автором, кількістю сторінок і поточною сторінкою."""

    def __init__(
        self,
        title: str,
        author: str,
        pages: int,
        current_page: int = 0,
    ) -> None:
        if pages < 0:
            raise ValueError("pages must be non-negative")
        if not 0 <= current_page <= pages:
            raise ValueError("current_page out of range")
        self.title = title
        self.author = author
        self.pages = pages
        self.current_page = current_page

    def read(self, n: int) -> None:
        """Прочитати n сторінок (не далі останньої)."""
        if n < 0:
            raise ValueError("n must be non-negative")
        self.current_page = min(self.pages, self.current_page + n)

    def progress(self) -> float:
        """Відсоток прочитаного (0..100)."""
        if self.pages == 0:
            return 100.0
        return (self.current_page / self.pages) * 100

    def is_finished(self) -> bool:
        """Чи дочитана книга до кінця."""
        return self.current_page >= self.pages

    def __repr__(self) -> str:
        return f"Book({self.title!r}, {self.author!r}, {self.pages})"


def demo() -> None:
    b1 = Book("Кобзар", "Шевченко", 320)
    b2 = Book("Енеїда", "Котляревський", 180, 50)
    b1.read(100)
    print(b1.title, "progress=", round(b1.progress(), 1), "% finished?", b1.is_finished())
    print(b2.title, "page=", b2.current_page)
    b2.read(200)
    print(b2.title, "finished?", b2.is_finished())


# --- тести ---

def test_read_and_progress() -> None:
    b = Book("Test", "Author", 100)
    b.read(25)
    assert b.current_page == 25
    assert b.progress() == 25.0
    assert not b.is_finished()


def test_finish_exactly() -> None:
    b = Book("Test", "Author", 50)
    b.read(50)
    assert b.current_page == 50
    assert b.is_finished()
    assert b.progress() == 100.0


def test_read_beyond_end() -> None:
    b = Book("Test", "Author", 50)
    b.read(100)
    assert b.current_page == 50
    assert b.is_finished()


def test_zero_pages() -> None:
    b = Book("Empty", "Author", 0)
    assert b.is_finished()
    assert b.progress() == 100.0


def test_initial_page() -> None:
    b = Book("Test", "Author", 100, current_page=40)
    assert b.current_page == 40
    assert b.progress() == 40.0


def test_negative_pages_raises() -> None:
    try:
        Book("Bad", "Author", -10)
        assert False, "should raise"
    except ValueError:
        pass


def test_bad_current_page_raises() -> None:
    try:
        Book("Bad", "Author", 100, current_page=150)
        assert False, "should raise"
    except ValueError:
        pass


def test_negative_read_raises() -> None:
    b = Book("Test", "Author", 50)
    try:
        b.read(-5)
        assert False, "should raise"
    except ValueError:
        pass


def test_independence() -> None:
    a = Book("A", "X", 100)
    b = Book("B", "Y", 200)
    a.read(50)
    assert a.current_page == 50
    assert b.current_page == 0


if __name__ == "__main__":
    demo()
