"""Задача 9.10 — AppError, NotFoundError, UserNotFoundError, BatchError, process_all…"""

import pytest


class AppError(Exception):
    """Base error of the application."""


class NotFoundError(AppError):
    """Repository has no such key."""

    def __init__(self, key: int):
        """Remember the key."""
        super().__init__(f"Key {key} not found.")
        self.key = key


class UserNotFoundError(AppError):
    """There is no such user."""

    def __init__(self, user_id: int):
        """Remember the user id."""
        super().__init__(f"User {user_id} not found.")
        self.user_id = user_id


class BatchError(AppError):
    """Some items were not processed."""

    def __init__(self, errors: list[Exception]):
        """Remember all errors."""
        super().__init__(f"Errors: {len(errors)}.")
        self.errors = errors


def process_all(items: list, fn) -> list:
    """Process every item and report all errors at the end."""
    results = []
    errors = []

    for item in items:
        try:
            results.append(fn(item))
        except Exception as error:
            errors.append(error)

    if errors:
        raise BatchError(errors)

    return results


class Repository:
    """Storage of items by id."""

    def __init__(self, items: dict[int, str]):
        """Create a repository."""
        self._items = dict(items)

    def get(self, item_id: int) -> str:
        """Return an item by id."""
        if item_id not in self._items:
            raise NotFoundError(item_id)

        return self._items[item_id]


class UserService:
    """Works with users from a repository."""

    def __init__(self, repository: Repository):
        """Create a service."""
        self.repository = repository

    def get_user(self, user_id: int) -> str:
        """Return a user by id."""
        try:
            return self.repository.get(user_id)
        except NotFoundError as error:
            raise UserNotFoundError(user_id) from error


def demo() -> None:
    # get user
    service = UserService(Repository({1: 'Ivan'}))
    print('service.get_user(1)', "->", service.get_user(1))


# --- тести ---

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


if __name__ == "__main__":
    demo()
