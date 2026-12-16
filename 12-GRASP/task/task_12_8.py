"""Задача 12.8 — ChatRoom, ChatUser."""

import pytest


class ChatRoom:
    """Indirection: users talk through the room, not directly."""

    def __init__(self):
        """Create an empty room."""
        self._users = []

    def add(self, user):
        """Add a user to the room."""
        self._users.append(user)

    def remove(self, user):
        """Remove a user from the room."""
        self._users.remove(user)

    def broadcast(self, sender, text: str):
        """Send the text to everyone except the sender."""
        for user in self._users:
            if user is not sender:
                user.receive(f"{sender.name}: {text}")


class ChatUser:
    """Indirection: knows only the room, not other users."""

    def __init__(self, name: str):
        """Create a user."""
        self.name = name
        self._room: ChatRoom | None = None
        self._messages: list[str] = []

    @property
    def messages(self) -> tuple[str, ...]:
        """Received messages."""
        return tuple(self._messages)

    def join(self, room: ChatRoom):
        """Enter a room and leave the previous one."""
        self.leave()
        room.add(self)
        self._room = room

    def leave(self):
        """Leave the room."""
        if self._room is not None:
            self._room.remove(self)
            self._room = None

    def say(self, text: str):
        """Send a message to the room."""
        if self._room is None:
            raise RuntimeError("User is not in a room.")

        self._room.broadcast(self, text)

    def receive(self, message: str):
        """Save a received message."""
        self._messages.append(message)


def demo() -> None:
    # sender does not receive message
    ivan, olena = create_chat()
    ivan.say('Hi')
    print('olena.messages', "->", olena.messages)
    print('ivan.messages', "->", ivan.messages)

    # no messages after leave
    ivan, olena = create_chat()
    olena.leave()
    ivan.say('Hi')
    print('olena.messages', "->", olena.messages)


# --- тести ---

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


if __name__ == "__main__":
    demo()
