"""Тести для Book (задача 1.4)."""

from book import Book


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
