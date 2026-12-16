"""Тести до задачі 9.1."""

import pytest

from task_9_1 import Account, AccountClosedError, BankError, InsufficientFundsError


def test_withdraw_too_much_keeps_data():
    account = Account()
    account.deposit(100)

    with pytest.raises(InsufficientFundsError) as info:
        account.withdraw(150)

    assert (info.value.balance, info.value.needed) == (100, 150)


def test_closed_account():
    account = Account()
    account.close()

    with pytest.raises(AccountClosedError):
        account.deposit(1)


@pytest.mark.parametrize("amount", [-1, 0, 10])
def test_bank_error_catches_all(amount):
    with pytest.raises(BankError):
        Account().withdraw(amount)


def test_withdraw():
    account = Account()
    account.deposit(100)

    account.withdraw(100)

    assert account.balance == 0
