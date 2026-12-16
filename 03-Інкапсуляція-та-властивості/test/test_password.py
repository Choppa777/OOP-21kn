"""Тести для Password (тема 03)."""

import pytest

from password import Password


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
