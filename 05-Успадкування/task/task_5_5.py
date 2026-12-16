"""Задача 5.5 — Account, CheckingAccount, SavingsAccount."""

import pytest


class Account:
    """Account that can't have a negative balance."""

    def __init__(self, balance: float = 0):
        self.balance = balance

    def withdraw(self, amount: float):
        self._check_amount(amount)

        if amount > self.balance:
            raise ValueError("Not enough money.")

        self.balance -= amount

    def _check_amount(self, amount: float):
        if amount <= 0:
            raise ValueError("Amount must be positive.")


class CheckingAccount(Account):
    """Account with an overdraft limit."""

    def __init__(self, balance: float, overdraft: float):
        super().__init__(balance)
        self.overdraft = overdraft

    def withdraw(self, amount: float):
        self._check_amount(amount)

        if amount > self.balance + self.overdraft:
            raise ValueError("Overdraft limit exceeded.")

        self.balance -= amount


class SavingsAccount(Account):
    """Account that earns interest."""

    def __init__(self, balance: float, rate: float):
        super().__init__(balance)
        self.rate = rate

    def add_interest(self):
        self.balance += self.balance * self.rate / 100


def demo() -> None:
    # add interest
    account = SavingsAccount(1000, 10)
    account.add_interest()
    print('account.balance', "->", account.balance)

    # overdraft
    account = CheckingAccount(100, 50)
    account.withdraw(150)
    print('account.balance', "->", account.balance)
    print('isinstance(account, Account)', "->", isinstance(account, Account))


# --- тести ---

def test_account_cannot_go_negative():
    with pytest.raises(ValueError):
        Account(10).withdraw(20)


def test_add_interest():
    account = SavingsAccount(1000, 10)

    account.add_interest()

    assert account.balance == 1100


def test_overdraft():
    account = CheckingAccount(100, 50)

    account.withdraw(150)

    assert account.balance == -50
    assert isinstance(account, Account)


def test_overdraft_limit():
    with pytest.raises(ValueError):
        CheckingAccount(100, 50).withdraw(151)


if __name__ == "__main__":
    demo()
