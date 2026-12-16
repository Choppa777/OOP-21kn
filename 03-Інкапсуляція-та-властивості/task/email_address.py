"""Тема 03 — Email."""

import pytest


class Email:
    """Validated email address."""

    def __init__(self, address: str):
        """Create an email."""
        self.address = address

    @property
    def address(self) -> str:
        """Full address."""
        return self._address

    @address.setter
    def address(self, value: str):
        """Set a correct address."""
        if not self._is_correct(value):
            raise ValueError("Incorrect email address.")

        self._address = value

    @property
    def user(self) -> str:
        """Part before '@'."""
        return self.address.split("@")[0]

    @property
    def domain(self) -> str:
        """Part after '@'."""
        return self.address.split("@")[1]

    @staticmethod
    def _is_correct(address: str) -> bool:
        """Check one '@', non-empty parts and a dot in domain."""
        if address.count("@") != 1:
            return False

        user, domain = address.split("@")
        labels = domain.split(".")

        return bool(user) and len(labels) > 1 and all(labels)


def demo() -> None:
    # user and domain
    email = Email('ivan@mail.com')
    print('email.user', "->", email.user)
    print('email.domain', "->", email.domain)


# --- тести ---

def test_user_and_domain():
    email = Email("ivan@mail.com")

    assert email.user == "ivan"
    assert email.domain == "mail.com"


@pytest.mark.parametrize("address", [
    "ivan.mail.com", "a@b@mail.com", "@mail.com", "ivan@mail", "ivan@.com",
])
def test_incorrect_address_fails(address):
    with pytest.raises(ValueError):
        Email(address)


def test_domain_is_read_only():
    email = Email("ivan@mail.com")

    with pytest.raises(AttributeError):
        email.domain = "other.com"


if __name__ == "__main__":
    demo()
