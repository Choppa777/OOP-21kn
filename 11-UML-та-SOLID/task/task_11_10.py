"""Задача 11.10 — User, UserRepository, Notifier, Validator, EmailValidator…"""

from abc import ABC, abstractmethod
from dataclasses import dataclass


@dataclass(frozen=True)
class User:
    """New user."""

    email: str
    password: str


class UserRepository(ABC):
    """Storage of users."""

    @abstractmethod
    def save(self, user: User):
        pass


class Notifier(ABC):
    """Sends messages to users."""

    @abstractmethod
    def notify(self, user: User, message: str):
        pass


class Validator(ABC):
    """Rule that a user must follow."""

    @abstractmethod
    def validate(self, user: User) -> str | None:
        """Return an error message or None."""


class EmailValidator(Validator):
    """Email must contain '@'."""

    def validate(self, user: User) -> str | None:
        return None if "@" in user.email else "Incorrect email."


class PasswordValidator(Validator):
    """Password must be long enough."""

    MIN_LENGTH = 8

    def validate(self, user: User) -> str | None:
        if len(user.password) < self.MIN_LENGTH:
            return "Password is too short."

        return None


class RegistrationService:
    """Validates, saves and notifies a new user."""

    def __init__(self, validators: list[Validator],
                 repository: UserRepository, notifier: Notifier):
        self._validators = list(validators)
        self._repository = repository
        self._notifier = notifier

    def register(self, user: User) -> list[str]:
        """Return errors. The user is saved if there are none."""
        errors = self._validate(user)

        if errors:
            return errors

        self._repository.save(user)
        self._notifier.notify(user, "Welcome!")

        return []

    def _validate(self, user: User) -> list[str]:
        messages = (rule.validate(user) for rule in self._validators)

        return [message for message in messages if message]


def demo() -> None:
    # successful registration
    user = User('a@b.com', 'password1')
    result = register(user, [EmailValidator(), PasswordValidator()])
    print('result', "->", result)

    # all errors are returned
    rules = [EmailValidator(), PasswordValidator()]
    errors, users, messages = register(User('a', '1'), rules)
    print('errors', "->", errors)
    print('users == messages == []', "->", users == messages == [])


# --- тести ---

class FakeRepository(UserRepository):
    def __init__(self):
        self.users = []

    def save(self, user):
        self.users.append(user)


class FakeNotifier(Notifier):
    def __init__(self):
        self.messages = []

    def notify(self, user, message):
        self.messages.append(message)


def register(user: User, rules: list[Validator]):
    repository, notifier = FakeRepository(), FakeNotifier()
    service = RegistrationService(rules, repository, notifier)

    return service.register(user), repository.users, notifier.messages


def test_successful_registration():
    user = User("a@b.com", "password1")

    result = register(user, [EmailValidator(), PasswordValidator()])

    assert result == ([], [user], ["Welcome!"])


def test_all_errors_are_returned():
    rules = [EmailValidator(), PasswordValidator()]

    errors, users, messages = register(User("a", "1"), rules)

    assert errors == ["Incorrect email.", "Password is too short."]
    assert users == messages == []


def test_new_rule_needs_no_changes():
    class DomainValidator(Validator):
        def validate(self, user):
            return None if user.email.endswith(".ua") else "Only .ua"

    errors, _, _ = register(User("a@b.com", "password1"), [DomainValidator()])

    assert errors == ["Only .ua"]


if __name__ == "__main__":
    demo()
