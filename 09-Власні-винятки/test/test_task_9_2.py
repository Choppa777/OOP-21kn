"""Тести до задачі 9.2."""

import pytest

from task_9_2 import ValidationError, collect_errors, validate_user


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
