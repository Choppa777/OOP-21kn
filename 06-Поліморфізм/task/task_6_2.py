"""Задача 6.2 — Notifier, broadcast, EmailNotifier, PushNotifier, SmsNotifier."""

from abc import ABC, abstractmethod


class Notifier(ABC):
    """Base notification sender."""

    @abstractmethod
    def send(self, to: str, text: str) -> str:
        """Send a message and return what was sent."""


def broadcast(notifiers: list[Notifier], to: str, text: str) -> list[str]:
    """Send the text with every notifier."""
    return [notifier.send(to, text) for notifier in notifiers]


class EmailNotifier(Notifier):
    """Sends notifications by email."""

    def send(self, to: str, text: str) -> str:
        """Send an email."""
        return f"Email to {to}: {text}"


class PushNotifier(Notifier):
    """Sends push notifications."""

    def send(self, to: str, text: str) -> str:
        """Send a push notification."""
        return f"Push to {to}: {text}"


class SmsNotifier(Notifier):
    """Sends short text messages."""

    MAX_LENGTH = 20

    def send(self, to: str, text: str) -> str:
        """Send an SMS with the text cut to 20 characters."""
        return f"SMS to {to}: {text[:self.MAX_LENGTH]}"


def demo() -> None:
    # sms cuts text
    message = SmsNotifier().send('Ivan', 'a' * 30)
    print('message', "->", message)

    # broadcast returns all messages
    messages = broadcast([EmailNotifier(), PushNotifier()], 'Ivan', 'Hi')
    print('messages', "->", messages)

    # broadcast without notifiers
    print("broadcast([], 'Ivan', 'Hi')", "->", broadcast([], 'Ivan', 'Hi'))


# --- тести ---

def test_sms_cuts_text():
    message = SmsNotifier().send("Ivan", "a" * 30)

    assert message == "SMS to Ivan: " + "a" * 20


def test_broadcast_returns_all_messages():
    messages = broadcast([EmailNotifier(), PushNotifier()], "Ivan", "Hi")

    assert messages == ["Email to Ivan: Hi", "Push to Ivan: Hi"]


def test_broadcast_without_notifiers():
    assert broadcast([], "Ivan", "Hi") == []


if __name__ == "__main__":
    demo()
