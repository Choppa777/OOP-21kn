"""Задача 6.3 — chorus, Duck, Person, Robot."""


def chorus(objs: list) -> list[str]:
    """Collect quotes from objects that have quote()."""
    return [obj.quote() for obj in objs if hasattr(obj, "quote")]


class Duck:
    """Duck that can say a quote."""

    def quote(self) -> str:
        """Return a quote."""
        return "Quack!"


class Person:
    """Person that can say a quote."""

    def quote(self) -> str:
        """Return a quote."""
        return "Hello!"


class Robot:
    """Robot that can say a quote."""

    def quote(self) -> str:
        """Return a quote."""
        return "Beep-boop."


def demo() -> None:
    # collects quotes
    print('chorus([Duck(), Robot()])', "->", chorus([Duck(), Robot()]))

    # skips objects without quote
    print("chorus([1, Person(), 'text'])", "->", chorus([1, Person(), 'text']))

    # empty list
    print('chorus([])', "->", chorus([]))


# --- тести ---

def test_collects_quotes():
    assert chorus([Duck(), Robot()]) == ["Quack!", "Beep-boop."]


def test_skips_objects_without_quote():
    assert chorus([1, Person(), "text"]) == ["Hello!"]


def test_empty_list():
    assert chorus([]) == []


if __name__ == "__main__":
    demo()
