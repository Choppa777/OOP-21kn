"""Тести до задачі 9.10."""

import pytest

from task_9_10 import (
    process_all,
    BatchError,
    NotFoundError,
    UserNotFoundError,
    Repository,
    UserService,
)


def test_get_user():
    service = UserService(Repository({1: "Ivan"}))

    assert service.get_user(1) == "Ivan"


def test_error_is_chained():
    service = UserService(Repository({}))

    with pytest.raises(UserNotFoundError) as info:
        service.get_user(5)

    assert info.value.user_id == 5
    assert isinstance(info.value.__cause__, NotFoundError)


def test_process_all_collects_errors():
    processed = []

    def save(item):
        processed.append(int(item))

    with pytest.raises(BatchError) as info:
        process_all(["1", "a", "2", "b"], save)

    assert processed == [1, 2]
    assert len(info.value.errors) == 2
