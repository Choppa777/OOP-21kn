"""Тести до задачі 6.2."""

from task_6_2 import broadcast, EmailNotifier, PushNotifier, SmsNotifier


def test_sms_cuts_text():
    message = SmsNotifier().send("Ivan", "a" * 30)

    assert message == "SMS to Ivan: " + "a" * 20


def test_broadcast_returns_all_messages():
    messages = broadcast([EmailNotifier(), PushNotifier()], "Ivan", "Hi")

    assert messages == ["Email to Ivan: Hi", "Push to Ivan: Hi"]


def test_broadcast_without_notifiers():
    assert broadcast([], "Ivan", "Hi") == []
