"""Тести до задачі 12.8."""

import pytest

from task_12_8 import ChatRoom, ChatUser


def create_chat():
    room = ChatRoom()
    ivan, olena = ChatUser("Ivan"), ChatUser("Olena")
    ivan.join(room)
    olena.join(room)

    return ivan, olena


def test_sender_does_not_receive_message():
    ivan, olena = create_chat()

    ivan.say("Hi")

    assert olena.messages == ("Ivan: Hi",)
    assert ivan.messages == ()


def test_no_messages_after_leave():
    ivan, olena = create_chat()
    olena.leave()

    ivan.say("Hi")

    assert olena.messages == ()


def test_say_outside_room_fails():
    with pytest.raises(RuntimeError):
        ChatUser("Petro").say("Hi")
