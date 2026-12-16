"""Задача 6.5 — TextFormatter, CensorFormatter, Pipeline, ReverseFormatter, TrimFormatter…"""

from abc import ABC, abstractmethod


class TextFormatter(ABC):
    """Base text formatter."""

    @abstractmethod
    def format(self, s: str) -> str:
        """Return formatted string."""


class CensorFormatter(TextFormatter):
    """Replaces forbidden words with stars."""

    def __init__(self, words: list[str]):
        """Remember forbidden words."""
        self.words = list(words)

    def format(self, s: str) -> str:
        """Return censored string."""
        for word in self.words:
            s = s.replace(word, "*" * len(word))

        return s


class Pipeline:
    """Applies formatters one by one."""

    def __init__(self, formatters: list[TextFormatter]):
        """Create a pipeline."""
        self.formatters = list(formatters)

    def format(self, s: str) -> str:
        """Pass the string through all formatters."""
        for formatter in self.formatters:
            s = formatter.format(s)

        return s


class ReverseFormatter(TextFormatter):
    """Reverses the text."""

    def format(self, s: str) -> str:
        """Return formatted string."""
        return s[::-1]


class TrimFormatter(TextFormatter):
    """Removes spaces around the text."""

    def format(self, s: str) -> str:
        """Return formatted string."""
        return s.strip()


class UpperFormatter(TextFormatter):
    """Makes all letters big."""

    def format(self, s: str) -> str:
        """Return formatted string."""
        return s.upper()


def demo() -> None:
    # censor
    print("CensorFormatter(['bad']).format('a bad day')", "->", CensorFormatter(['bad']).format('a bad day'))

    # pipeline applies in order
    pipeline = Pipeline([TrimFormatter(), UpperFormatter(), ReverseFormatter()])
    print("pipeline.format(' abc ')", "->", pipeline.format(' abc '))

    # empty pipeline
    print("Pipeline([]).format('abc')", "->", Pipeline([]).format('abc'))


# --- тести ---

def test_censor():
    assert CensorFormatter(["bad"]).format("a bad day") == "a *** day"


def test_pipeline_applies_in_order():
    pipeline = Pipeline(
        [TrimFormatter(), UpperFormatter(), ReverseFormatter()])

    assert pipeline.format(" abc ") == "CBA"


def test_empty_pipeline():
    assert Pipeline([]).format("abc") == "abc"


if __name__ == "__main__":
    demo()
