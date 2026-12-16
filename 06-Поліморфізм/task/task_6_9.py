"""Задача 6.9 — Document, Heading, Paragraph, BulletList, Html…"""

from abc import ABC, abstractmethod
from dataclasses import dataclass
from html import escape


class Document(ABC):
    """Base document format."""

    def render(self, elements: list) -> str:
        """Render all elements in this format."""
        return "\n".join(element.render(self) for element in elements)

    @abstractmethod
    def heading(self, text: str) -> str:
        """Format a heading."""

    @abstractmethod
    def paragraph(self, text: str) -> str:
        """Format a paragraph."""

    @abstractmethod
    def bullet_list(self, items: tuple[str, ...]) -> str:
        """Format a list."""


@dataclass(frozen=True)
class Heading:
    """Title of a document."""

    text: str

    def render(self, document) -> str:
        """Render itself as a heading."""
        return document.heading(self.text)


@dataclass(frozen=True)
class Paragraph:
    """Paragraph of text."""

    text: str

    def render(self, document) -> str:
        """Render itself as a paragraph."""
        return document.paragraph(self.text)


@dataclass(frozen=True)
class BulletList:
    """List of items."""

    items: tuple[str, ...]

    def render(self, document) -> str:
        """Render itself as a list."""
        return document.bullet_list(self.items)


class Html(Document):
    """Document in HTML."""

    def heading(self, text: str) -> str:
        """HTML heading."""
        return f"<h1>{escape(text)}</h1>"

    def paragraph(self, text: str) -> str:
        """HTML paragraph."""
        return f"<p>{escape(text)}</p>"

    def bullet_list(self, items: tuple[str, ...]) -> str:
        """HTML unordered list."""
        rows = "".join(f"<li>{escape(item)}</li>" for item in items)

        return f"<ul>{rows}</ul>"


class Markdown(Document):
    """Document in Markdown."""

    def heading(self, text: str) -> str:
        """Markdown heading."""
        return f"# {text}"

    def paragraph(self, text: str) -> str:
        """Paragraph followed by an empty line."""
        return f"{text}\n"

    def bullet_list(self, items: tuple[str, ...]) -> str:
        """Markdown list."""
        return "\n".join(f"- {item}" for item in items)


class PlainText(Document):
    """Document without markup."""

    def heading(self, text: str) -> str:
        """Heading in capital letters."""
        return text.upper()

    def paragraph(self, text: str) -> str:
        """Paragraph as it is."""
        return text

    def bullet_list(self, items: tuple[str, ...]) -> str:
        """Every item on a new line."""
        return "\n".join(f"* {item}" for item in items)


def demo() -> None:
    # plain text
    print('PlainText().render(ELEMENTS)', "->", PlainText().render(ELEMENTS))

    # markdown
    print('Markdown().render(ELEMENTS)', "->", Markdown().render(ELEMENTS))

    # html
    expected = '<h1>Title</h1>\n<p>Text</p>\n<ul><li>a</li><li>b</li></ul>'
    print('Html().render(ELEMENTS)', "->", Html().render(ELEMENTS))


# --- тести ---

ELEMENTS = [Heading("Title"), Paragraph("Text"), BulletList(("a", "b"))]


def test_plain_text():
    assert PlainText().render(ELEMENTS) == "TITLE\nText\n* a\n* b"


def test_markdown():
    assert Markdown().render(ELEMENTS) == "# Title\nText\n\n- a\n- b"


def test_html():
    expected = "<h1>Title</h1>\n<p>Text</p>\n<ul><li>a</li><li>b</li></ul>"

    assert Html().render(ELEMENTS) == expected


if __name__ == "__main__":
    demo()
