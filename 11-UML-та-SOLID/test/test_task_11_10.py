"""Тести до задачі 11.10."""

from task_11_10 import (
    Notifier,
    UserRepository,
    RegistrationService,
    User,
    EmailValidator,
    PasswordValidator,
    Validator,
)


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
