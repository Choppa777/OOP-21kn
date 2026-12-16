"""Тести для Email (тема 03)."""

import pytest

from email_address import Email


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
