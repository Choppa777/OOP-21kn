"""Тести для BankAccount (тема 03)."""

import pytest

from bank_account import BankAccount


def test_deposit_and_withdraw_change_balance():
    account = BankAccount("Ivan")

    account.deposit(100)
    account.withdraw(30)

    assert account.balance == 70


def test_withdraw_more_than_balance_fails():
    account = BankAccount("Ivan", 10)

    with pytest.raises(ValueError):
        account.withdraw(20)


def test_history_returns_copy():
    account = BankAccount("Ivan")
    account.deposit(100)

    account.history().clear()

    assert account.history() == [("deposit", 100)]


def test_balance_is_read_only():
    account = BankAccount("Ivan")

    with pytest.raises(AttributeError):
        account.balance = 1000
