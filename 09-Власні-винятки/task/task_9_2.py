"""Задача 9.2 — UserDataError, ValidationError, is_correct_name, is_correct_age, is_correct_email…"""

import pytest


class UserDataError(Exception):
    """Base error of user data."""


class ValidationError(UserDataError):
    """A field of the user is incorrect."""

    def __init__(self, field: str, message: str):
        """Remember the field and the message."""
        super().__init__(f"{field}: {message}")
        self.field = field
        self.message = message


MAX_AGE = 150


def is_correct_name(name) -> bool:
    """Check that the name is a non-empty string."""
    return isinstance(name, str) and bool(name.strip())


def is_correct_age(age) -> bool:
    """Check that the age is from 0 to 150."""
    return isinstance(age, int) and 0 <= age <= MAX_AGE


def is_correct_email(email) -> bool:
    """Check that the email has '@'."""
    return isinstance(email, str) and "@" in email


RULES = (
    ("name", is_correct_name, "can't be empty"),
    ("age", is_correct_age, "must be from 0 to 150"),
    ("email", is_correct_email, "must contain '@'"),
)


def collect_errors(data: dict) -> list[ValidationError]:
    """Return errors of all incorrect fields."""
    return [ValidationError(field, message)
            for field, is_correct, message in RULES
            if not is_correct(data.get(field))]


def validate_user(data: dict):
    """Raise the error of the first incorrect field."""
    errors = collect_errors(data)

    if errors:
        raise errors[0]


def demo() -> None:
    # correct user has no errors
    validate_user(CORRECT)
    print('collect_errors(CORRECT)', "->", collect_errors(CORRECT))

    # collect errors returns all
    fields = [error.field for error in collect_errors({})]
    print('fields', "->", fields)


# --- тести ---

CORRECT = {"name": "Ivan", "age": 20, "email": "ivan@mail.com"}


def test_correct_user_has_no_errors():
    validate_user(CORRECT)

    assert collect_errors(CORRECT) == []


def test_raises_on_first_incorrect_field():
    data = {"name": "Ivan", "age": 200, "email": "wrong"}

    with pytest.raises(ValidationError) as info:
        validate_user(data)

    assert info.value.field == "age"


def test_collect_errors_returns_all():
    fields = [error.field for error in collect_errors({})]

    assert fields == ["name", "age", "email"]


if __name__ == "__main__":
    demo()
