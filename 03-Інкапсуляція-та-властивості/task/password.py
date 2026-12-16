"""Тема 03 — Password."""

import hashlib

import pytest


class Password:
    """Stores only a hash of the password."""

    MIN_LENGTH = 8

    def __init__(self, password: str):
        """Create from a new password."""
        self.set(password)

    def set(self, new_password: str):
        """Change the password."""
        if len(new_password) < self.MIN_LENGTH:
            raise ValueError("Password is too short.")

        self._hash = self._calculate_hash(new_password)

    def check(self, candidate: str) -> bool:
        """Check whether the candidate matches the password."""
        return self._calculate_hash(candidate) == self._hash

    @staticmethod
    def _calculate_hash(text: str) -> str:
        """Return SHA-256 hash of the text."""
        return hashlib.sha256(text.encode()).hexdigest()


def demo() -> None:
    # check correct password
    print("Password('qwerty123').check('qwerty123')", "->", Password('qwerty123').check('qwerty123'))

    # check wrong password
    print("Password('qwerty123').check('qwerty124')", "->", Password('qwerty123').check('qwerty124'))


# --- тести ---

def test_check_correct_password():
    assert Password("qwerty123").check("qwerty123")


def test_check_wrong_password():
    assert not Password("qwerty123").check("qwerty124")


def test_short_password_fails():
    with pytest.raises(ValueError):
        Password("1234567")


def test_password_is_not_stored():
    password = Password("qwerty123")

    assert "qwerty123" not in vars(password).values()


if __name__ == "__main__":
    demo()
